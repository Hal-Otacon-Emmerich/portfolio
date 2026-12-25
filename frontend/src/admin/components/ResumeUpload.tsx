import { useId, useRef, useState } from 'react';
import type { Lang, Profile } from '../../api/types';
import { adminApi } from '../api/adminApi';
import { errorMessage } from '../lib/utils';
import { useToast } from './feedback';
import { Field } from './fields';

/** Тот же предел, что MAX_RESUME_SIZE на бэкенде. */
const MAX_SIZE = 4 * 1024 * 1024;

interface ResumeUploadProps {
  lang: Lang;
  label: string;
  url: string;
  onUploaded: (profile: Profile) => void;
}

/** Загрузка PDF с резюме для одного языка. Окончательно файл проверяет сервер. */
export function ResumeUpload({ lang, label, url, onUploaded }: ResumeUploadProps) {
  const id = useId();
  const input = useRef<HTMLInputElement>(null);
  const toast = useToast();
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState<string>();

  const upload = async (file: File) => {
    if (file.type !== 'application/pdf') return setError('Нужен файл PDF');
    if (file.size > MAX_SIZE) return setError('Файл больше 4 МБ');
    setError(undefined);
    setUploading(true);
    try {
      onUploaded(await adminApi.uploadResume(lang, file));
      toast('success', `Резюме (${lang.toUpperCase()}) загружено`);
    } catch (err) {
      setError(errorMessage(err));
    } finally {
      setUploading(false);
    }
  };

  return (
    <Field label={label} htmlFor={id} error={error}>
      <div className="af-file">
        <a href={url} target="_blank" rel="noopener noreferrer" className="af-file__link">
          {url.split('/').pop()}
        </a>
        <button type="button" className="btn btn--sm" disabled={uploading} onClick={() => input.current?.click()}>
          {uploading ? 'Загрузка…' : 'Заменить PDF'}
        </button>
        <input
          ref={input}
          id={id}
          type="file"
          accept="application/pdf"
          hidden
          onChange={(e) => {
            const file = e.target.files?.[0];
            e.target.value = ''; // чтобы тот же файл можно было выбрать ещё раз
            if (file) void upload(file);
          }}
        />
      </div>
    </Field>
  );
}
