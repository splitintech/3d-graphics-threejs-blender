// Publish portable failure evidence without process arguments, stack paths or profiles.
export function portableError(error) {
  const raw = String(error.message || error);
  const summary = raw.split('\n')[0].replace(/\u001b\[[0-9;]*m/g, '')
    .replace(/\/(?:Users|private|var|Volumes|home|tmp|opt|Applications)\/[^\n]*/g, '<local-path>')
    .replace(/https?:\/\/127\.0\.0\.1:\d+/g, '<test-origin>');
  let reason = 'Verification assertion or browser operation failed; see summary.';
  if (raw.includes('sandbox_extension_issue_file_to_process')) reason = 'Host denied a browser child-process sandbox extension.';
  else if (raw.includes('RenderCompositorSWGL')) reason = 'Host could not map the browser software framebuffer.';
  else if (raw.includes('browserType.launch') && raw.includes('Timeout')) reason = 'Browser launch timed out before a usable page.';
  else if (raw.includes('page.waitForFunction') && raw.includes('Timeout')) reason = 'Viewer readiness timed out.';
  return { type: ['Error', 'TimeoutError', 'AssertionError'].includes(error.name) ? error.name : 'Error', summary, reason };
}
