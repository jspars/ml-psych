<script>
	/**
	 * PageHeader — interior page intro.
	 *
	 * Retires the v1 photo-banner header (background image + dark overlay +
	 * oversized title). The site stays calm and flat outside the landing hero
	 * (DESIGN §6.1), and imagery lands with redesign/assets — so this is
	 * type-first, echoing Hero a step down in scale. That keeps one h1 per page
	 * while the landing h1 stays the largest on the site.
	 *
	 * Copy is passed in by the page: `title` is the h1, `lead` an optional
	 * one-line summary under it.
	 */
	export let title;
	export let lead = '';
</script>

<header class="page-header">
	<div class="container">
		<h1>{title}</h1>
		{#if lead}
			<p class="page-header__lead">{lead}</p>
		{/if}
	</div>
</header>

<style>
	.page-header {
		padding-block: var(--space-l) var(--space-xs);
	}

	.page-header h1 {
		font-size: var(--step-3);
		max-width: 26ch;
	}

	.page-header__lead {
		max-width: var(--measure);
		margin-block-start: var(--space-s);
		color: var(--text-muted);
		font-size: var(--step-1);
		line-height: var(--leading-snug);
	}

	@media (min-width: 48rem) {
		.page-header {
			padding-block: var(--space-xl) var(--space-s);
		}
	}
</style>
