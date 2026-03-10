export default function Layout({ children }) {
  return (
    <div className="min-h-screen bg-surface">
      <main className="pb-16">{children}</main>
    </div>
  )
}
