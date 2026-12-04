import { useEffect, useRef } from 'react'
export function NewSessionDialog({ onCancel, onConfirm }: { onCancel: () => void; onConfirm: () => void }) {
  const dialog = useRef<HTMLDialogElement>(null)
  useEffect(() => { const element = dialog.current!; element.showModal(); return () => element.close() }, [])
  return <dialog ref={dialog} className="new-session-dialog" aria-labelledby="new-session-title" aria-describedby="new-session-description"
    onCancel={event => { event.preventDefault(); onCancel() }}
    onKeyDown={event => {
      if (event.key !== 'Tab') return
      const controls = dialog.current!.querySelectorAll<HTMLButtonElement>('button')
      const first = controls[0], last = controls[controls.length - 1]
      if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus() }
      else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus() }
    }}>
    <h2 id="new-session-title">Start a new session?</h2>
    <p id="new-session-description">Your current study material, settings and progress will be lost. Your original device file is preserved. You will choose the demo PDF and acknowledge it again.</p>
    <div className="session-actions"><button type="button" autoFocus onClick={onCancel}>Cancel</button>
      <button className="primary" type="button" onClick={onConfirm}>Start new session</button></div>
  </dialog>
}
