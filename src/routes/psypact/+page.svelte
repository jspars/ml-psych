<script>
	/**
	 * Inter-state therapy (PSYPACT) — v2. Content carried over verbatim from
	 * the v1 page; the illustration stays as the page's single visual. The
	 * external link to the PSYPACT map is the practice's only outbound
	 * reference on this page and keeps its target=_blank + rel=noreferrer.
	 */
	import { base } from '$app/paths';
	import PageHeader from '$lib/components/sections/PageHeader.svelte';
</script>

<PageHeader title="Inter-state Therapy" />

<section class="section psy">
	<div class="container psy__grid">
		<div class="prose stack">
			<p>
				Have you ever been forced to end your work with a therapist you really liked, because one of
				you relocated across state lines? PSYPACT&reg; was designed to allow licensed psychologists
				to conduct teletherapy services across state lines, and over 40 states have enacted
				legislation that allows licensed psychologists to provide out of state teletherapy.
			</p>
			<p>
				I have been given authorization (APIT14018) by the PSYPACT&reg; commission to practice
				telehealth in any participating state. To find out if you are in a PSYPACT&reg; state, see
				<a href="https://psypact.org/mpage/psypactmap" target="_blank" rel="noreferrer">
					the official PSYPACT Map</a
				>. If you are located in a PSYPACT&reg; state and are interested in learning more about
				working together virtually, complete the
				<a href="{base}/contact" data-sveltekit-reload>contact form</a>.
			</p>
		</div>

		<figure class="psy__figure">
			<img
				src="{base}/images/solo-tele-therapist.webp"
				alt="Illustration of a therapist working at a desk in front of a window at night"
				width="2464"
				height="1856"
				loading="lazy"
			/>
		</figure>
	</div>
</section>

<style>
	.psy {
		padding-block-start: 0;
	}

	.psy__grid {
		display: grid;
		gap: var(--space-l);
		align-items: start;
	}

	.psy__figure {
		margin: 0;
		max-width: 34rem;
	}

	.psy__figure img {
		display: block;
		width: 100%;
		height: auto;
		border-radius: var(--radius-m);
	}

	@media (min-width: 64rem) {
		.psy__grid {
			grid-template-columns: minmax(0, 1fr) minmax(0, 26rem);
			gap: var(--space-xl);
		}

		.psy__figure {
			justify-self: end;
		}
	}
</style>
