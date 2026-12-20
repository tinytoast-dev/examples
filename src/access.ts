export interface Viewer {
  tenantId: string;
  role: 'admin' | 'member' | 'guest';
}
export interface Doc {
  tenantId: string;
}

export function canViewDocument(viewer: Viewer, doc: Doc): boolean {
  if (viewer.tenantId !== doc.tenantId) {
    return false;
  }
  return viewer.role === 'admin' || viewer.role === 'member';
}
