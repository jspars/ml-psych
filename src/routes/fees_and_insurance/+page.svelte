<script>
	/**
	 * Fees & insurance — v2. Copy carried over verbatim from the v1 page;
	 * amounts live in Prices.svelte. The footnote markers (†/*) are the
	 * owner's, kept as superscripts tied to the notes below the panel.
	 */
	import PageHeader from '$lib/components/sections/PageHeader.svelte';
	import Prices from './Prices.svelte';
</script>

<PageHeader title="Fees" />

<section class="section fees">
	<div class="container">
		<div class="prose stack">
			<p>
				Currently, I work with a third-party platform to bill insurance for individuals located in
				Virginia only. Through this platform, I can accept commercial Aetna or Anthem/BCBS plans.
			</p>
			<p>
				If you do not have either of these insurance plans, or if you are located in a state other
				than Virginia, below are my self-pay rates and if meeting diagnostic criteria as required by
				insurance companies, I may be able to provide you with a receipt to file with your insurance
				company for out-of-network reimbursement.
			</p>
			<p><strong>Couples therapy is self-pay only.</strong> See FAQ for more information.</p>
		</div>

		<div class="fees__prices">
			<h2>Session fees</h2>
			<Prices />
		</div>

		<div class="fees__insurance prose">
			<h2>
				Insurances accepted<span class="fees__mark" aria-hidden="true">†*</span>
			</h2>
			<p>Commercial Anthem/BCBS and Aetna</p>
			<p class="fees__notes">
				<span aria-hidden="true">†</span> Couples therapy is not covered by most health insurance
				policies. See FAQ for more information.<br />
				<span aria-hidden="true">*</span> Currently accepting these insurances for people located in Virginia
				only.
			</p>
		</div>
	</div>
</section>

<style>
	.fees {
		padding-block-start: 0;
	}

	.fees__prices {
		margin-block: var(--space-l) var(--space-s);
	}

	.fees__prices h2 {
		font-size: var(--step-2);
		margin-block-end: var(--space-m);
	}

	.fees__insurance {
		padding-block-start: var(--space-m);
		border-block-start: 1px solid var(--border);
	}

	.fees__insurance h2 {
		font-size: var(--step-1);
	}

	.fees__mark {
		font-size: var(--step--1);
		vertical-align: super;
		color: var(--text-muted);
	}

	.fees__notes {
		margin-block-start: var(--space-2xs);
		font-size: var(--step--1);
		color: var(--text-muted);
	}
</style>
