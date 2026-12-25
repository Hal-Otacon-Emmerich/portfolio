import { ApiError, apiGet, USE_MOCKS } from './client';
import { mockDb } from './mockDb';
import * as seed from './mocks';
import type { Experience, Profile, ProjectDetail, ProjectRecord, ProjectSummary, StackGroup } from './types';

/**
 * Публичные данные сайта. Компоненты зовут только эти функции.
 *
 * VITE_USE_MOCKS=false — данные берутся из FastAPI. Если он не отвечает,
 * сайт показывает сохранённую копию из mocks.ts, а не ошибку.
 */

/** Сколько ждать ответа API, прежде чем показать сохранённую копию. */
const API_TIMEOUT_MS = 6000;

const fromMock = <T>(data: T): Promise<T> => Promise.resolve(data);

/**
 * Запрос к API с запасным вариантом. Ответы 4xx (например, 404 — такого проекта нет)
 * означают, что API работает, поэтому их не подменяем.
 */
async function withFallback<T>(path: string, fallback: () => T, signal?: AbortSignal): Promise<T> {
  const controller = new AbortController();
  const abort = () => controller.abort();
  const timer = setTimeout(abort, API_TIMEOUT_MS);
  signal?.addEventListener('abort', abort);
  try {
    return await apiGet<T>(path, controller.signal);
  } catch (err) {
    if (signal?.aborted) throw err;
    if (err instanceof ApiError && err.status < 500) throw err;
    console.warn(`API недоступен (${path}), показана сохранённая копия`, err);
    return fallback();
  } finally {
    clearTimeout(timer);
    signal?.removeEventListener('abort', abort);
  }
}

export const toSummary = ({ detail, ...rest }: ProjectRecord): ProjectSummary => ({
  ...rest,
  hasDetail: detail !== null,
});

const findDetail = (projects: ProjectRecord[], slug: string): ProjectDetail => {
  const record = projects.find((p) => p.slug === slug);
  if (!record?.detail) throw new ApiError('Project not found', 404);
  return { ...toSummary(record), ...record.detail };
};

export const portfolioApi = {
  getProfile: (signal?: AbortSignal): Promise<Profile> =>
    USE_MOCKS ? fromMock(mockDb.read().profile) : withFallback('/api/profile', () => seed.profile, signal),

  getProjects: (signal?: AbortSignal): Promise<ProjectSummary[]> =>
    USE_MOCKS
      ? fromMock(mockDb.read().projects.map(toSummary))
      : withFallback('/api/projects', () => seed.projects.map(toSummary), signal),

  getProjectDetail: async (slug: string, signal?: AbortSignal): Promise<ProjectDetail> =>
    USE_MOCKS
      ? findDetail(mockDb.read().projects, slug)
      : withFallback(`/api/projects/${encodeURIComponent(slug)}`, () => findDetail(seed.projects, slug), signal),

  getStack: (signal?: AbortSignal): Promise<StackGroup[]> =>
    USE_MOCKS ? fromMock(mockDb.read().stack) : withFallback('/api/stack', () => seed.stack, signal),

  getExperience: (signal?: AbortSignal): Promise<Experience[]> =>
    USE_MOCKS ? fromMock(mockDb.read().experience) : withFallback('/api/experience', () => seed.experience, signal),
};
