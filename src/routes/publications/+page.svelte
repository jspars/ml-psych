<script>
	/**
	 * Publications & presentations — v2. Content is data
	 * (`$lib/data/publications.js`, carried over verbatim from v1); this page
	 * only lays it out. Publication rows lead with the title, then the venue
	 * line, then the abstract-like description; presentations carry the same
	 * shape with the conference as the venue.
	 */
	import PageHeader from '$lib/components/sections/PageHeader.svelte';
	import { PUBLICATIONS, PRESENTATIONS } from '$lib/data/publications.js';
</script>

<PageHeader title="My publications and presentations" />

<section class="section pubs">
	<div class="container">
		<h2>Publications</h2>
		<ul class="pubs__list">
			{#each PUBLICATIONS as pub (pub.title)}
				<li class="pubs__item">
					<h3>{pub.title}</h3>
					<p class="pubs__meta">
						<em>{pub.journal}</em> · {pub.details} ({pub.year})
					</p>
					<p class="pubs__body">{pub.description}</p>
					{#if pub.href}
						<a href={pub.href}>{pub.href}</a>
					{/if}
				</li>
			{/each}
		</ul>

		<h2 class="pubs__second">Presentations</h2>
		<ul class="pubs__list">
			{#each PRESENTATIONS as pres (pres.title)}
				<li class="pubs__item">
					<h3>{pres.title}</h3>
					<p class="pubs__meta">
						{pres.event} · {pres.details} ({pres.year})
					</p>
					{#if pres.description}
						<p class="pubs__body">{pres.description}</p>
					{/if}
					{#if pres.href}
						<a href={pres.href}>{pres.href}</a>
					{/if}
				</li>
			{/each}
		</ul>
	</div>
</section>

<style>
	.pubs {
		padding-block-start: 0;
	}

	.pubs h2 {
		font-size: var(--step-2);
		margin-block-end: var(--space-m);
	}

	.pubs__second {
		margin-block-start: var(--space-xl);
		padding-block-start: var(--space-l);
		border-block-start: 1px solid var(--border);
	}

	.pubs__list {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		gap: var(--space-l);
	}

	.pubs__item h3 {
		font-size: var(--step-1);
		max-width: 46ch;
	}

	.pubs__meta {
		margin-block-start: var(--space-2xs);
		font-size: var(--step--1);
		color: var(--text-muted);
		max-width: var(--measure);
	}

	.pubs__body {
		margin-block-start: var(--space-2xs);
		max-width: var(--measure);
	}
</style>
