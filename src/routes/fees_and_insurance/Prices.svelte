<script>
	/**
	 * Session fees — v2 price cards built on the Card primitive (no media
	 * header; the amount is the visual anchor, set in the display face).
	 * Amounts are owner-owned content: update here only.
	 */
	import Card from '$lib/components/primitives/Card.svelte';

	const prices = [
		{ label: 'Individual sessions', amount: '$175' },
		{ label: 'Couples sessions', amount: '$200' }
	];
</script>

<div class="prices">
	{#each prices as price (price.label)}
		<Card shadow>
			<svelte:fragment slot="title">
				<h3 class="prices__label">{price.label}</h3>
			</svelte:fragment>
			<svelte:fragment slot="body">
				<p class="prices__amount">{price.amount}</p>
			</svelte:fragment>
		</Card>
	{/each}
</div>

<style>
	.prices {
		display: grid;
		gap: var(--space-s);
		max-width: 34rem;
	}

	.prices__label {
		font-size: var(--step-0);
		font-weight: var(--weight-medium);
		color: var(--text-muted);
	}

	.prices__amount {
		font-family: var(--font-display);
		font-size: var(--step-3);
		font-weight: var(--weight-bold);
		line-height: var(--leading-tight);
	}

	@media (min-width: 40rem) {
		.prices {
			grid-template-columns: repeat(2, minmax(0, 1fr));
		}
	}
</style>
