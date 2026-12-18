# Updates the blog posts from Google Docs once, before Jekyll reads the site.
# GitHub Pages ignores this folder, so it only ever runs on your own computer.
# Skip it with: SKIP_DOCS=1 jekyll build
Jekyll::Hooks.register :site, :after_init do |site|
  script = File.join(site.source, "_publish", "publish.py")
  config = File.join(site.source, "_publish", "posts.local.toml")
  if ENV["SKIP_DOCS"].nil? && File.exist?(config)
    puts "Updating posts from Google Docs..."
    $stdout.flush
    unless system("python3", script)
      Jekyll.logger.warn "Google Docs:", "some posts were not updated (see above); building with the existing files."
    end
  end
end
