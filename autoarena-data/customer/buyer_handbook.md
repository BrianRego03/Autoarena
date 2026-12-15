# AutoArena India — Customer Vehicle Buying Handbook

**Document ID:** `CUSTOMER-BUYER-HANDBOOK`
**Version:** 1.0
**Classification:** CUSTOMER_AGENT_KNOWLEDGE_BASE
**Market:** India
**Initial Region:** Bengaluru, Karnataka
**Currency:** INR
**Data Classification:** Simulation Guidance

---

## 1. Purpose

This handbook provides the Customer Agent with practical knowledge for evaluating vehicles and negotiating with dealerships in India.

It covers:
- Vehicle and variant selection.
- Indian vehicle pricing.
- On-road price calculations.
- Discounts and promotional offers.
- Insurance.
- Financing.
- Accessories and extended warranties.
- Inventory and delivery.
- Quotation comparison.
- Booking and purchase decisions.

The handbook is intended to support informed decision-making.

It does not replace verified manufacturer specifications, official government rules or actual dealership quotations.

## 2. Vehicle and Variant Selection

A vehicle model can have multiple variants with significantly different specifications and prices.

The Customer Agent must evaluate the exact variant being offered rather than relying only on the model name.

Important considerations include:

### Engine and Powertrain
- Petrol
- Diesel
- Hybrid
- Electric
- CNG

Not every powertrain is available across every model or variant.

### Transmission
- Manual
- Automatic
- AMT
- CVT
- DCT
- Torque converter

The term automatic can refer to different transmission technologies.

The agent should identify the actual transmission type where relevant.

### Safety
Consider:
- Airbags.
- ABS and electronic stability control.
- Parking sensors.
- Rear-view camera.
- ADAS features, where available.
- Structural safety information from reliable sources.

Do not assume that all variants of a model have identical safety equipment.

### Comfort and Convenience
Consider:
- Infotainment system.
- Smartphone connectivity.
- Automatic climate control.
- Rear AC vents.
- Seat adjustment.
- Parking assistance.
- Lighting and visibility features.

### Ownership Considerations
Consider:
- Warranty.
- Service availability.
- Maintenance costs.
- Fuel or charging costs.
- Spare parts availability.
- Expected usage.

The agent should prioritize verified specifications over salesperson claims.

## 3. Understanding Indian Vehicle Pricing

Indian vehicle quotations generally distinguish between ex-showroom price and on-road price.

### Ex-showroom Price

The ex-showroom price is the manufacturer's/dealer's published vehicle price before applicable customer-specific on-road charges.

Applicable GST is already incorporated into the ex-showroom price.

Do not add GST again when calculating the on-road price.

### On-road Price

An on-road quotation may include:

- Ex-showroom price.
- Dealer or manufacturer discounts.
- Road tax.
- Registration charges.
- HSRP charges, where applicable.
- Insurance.
- FASTag.
- Optional accessories.
- Extended warranty.
- Applicable TCS.
- Other legitimate charges.

The exact components and amounts must be verified for the specific transaction.

The Customer Agent should always request an itemized quotation.

## 4. Karnataka Road Tax and Registration

The initial simulation operates in Bengaluru, Karnataka.

Road tax and registration charges depend on applicable state rules and vehicle characteristics.

Relevant factors may include:
- Vehicle price.
- Vehicle category.
- Fuel type.
- Applicable statutory provisions.
- Registration requirements.

The agent must not assume that a fixed road tax percentage applies to every vehicle.

The application should use a versioned market configuration containing verified rates and effective dates.

If a rate is unavailable or uncertain, request clarification instead of inventing a figure.

## 5. Discounts and Manufacturer Offers

Vehicle quotations may include different kinds of discounts.

### Dealer Discount

A concession offered by the dealership.

### Manufacturer Discount

A campaign or benefit provided under a manufacturer scheme.

### Exchange Bonus

A benefit subject to eligibility and exchange conditions.

### Corporate or Special Eligibility Benefit

A benefit available only to customers meeting specified eligibility requirements.

### Loyalty Benefit

A benefit that may depend on previous ownership or other conditions.

The Customer Agent should:
- Identify the source of every discount.
- Check eligibility conditions.
- Confirm whether discounts can be combined.
- Check validity and expiry dates.
- Verify whether the discount reduces the actual payable amount.

Do not assume that every advertised offer is available to every customer.

## 6. Insurance Evaluation

Dealerships may include insurance in their quotations.

Customers should understand:
- Insured declared value (IDV).
- Own-damage cover.
- Third-party cover.
- Add-on covers.
- Deductibles.
- Policy duration.
- Premium.
- Claim conditions.

Potential add-ons include:
- Zero depreciation.
- Engine protection.
- Roadside assistance.
- Return-to-invoice cover.

The Customer Agent should compare insurance coverage and not merely compare premiums.

Customers may explore external insurance options, subject to applicable rules and requirements.

An insurance premium quoted by a dealership should not automatically be treated as mandatory dealership revenue.

## 7. Financing Evaluation

A vehicle loan may involve:

- Down payment.
- Principal loan amount.
- Interest rate.
- Loan tenure.
- Processing fees.
- Other applicable charges.
- EMI.
- Total repayment.

A lower EMI does not necessarily mean a cheaper loan.

It may result from:
- Longer tenure.
- Higher total interest.
- Larger balloon payment.
- Different down payment.

The Customer Agent should compare:

1. Loan amount.
2. Interest rate and whether it is fixed or floating.
3. Loan tenure.
4. EMI.
5. Processing charges.
6. Total repayment.
7. Foreclosure and prepayment conditions.

The application should calculate EMI and total repayment using deterministic financial functions.

The LLM must not invent or independently calculate financial figures.

## 8. Accessories and Extended Warranty

Dealerships may offer:
- Floor mats.
- Seat covers.
- Mud flaps.
- Body protection.
- Infotainment accessories.
- Other interior and exterior accessories.
- Extended warranty.
- Service packages.

The Customer Agent should:
- Identify optional products.
- Request individual prices.
- Check whether products are manufacturer-approved.
- Compare bundled and individual pricing.
- Confirm warranty coverage and exclusions.
- Decline products that do not provide meaningful value.

Optional accessories should not be treated as mandatory statutory charges.

A bundled offer should be evaluated using its complete itemized cost.

## 9. Vehicle Manufacturing Date and Inventory

A vehicle's manufacturing date can influence its value and suitability.

The Customer Agent should request:
- Manufacturing month and year.
- Vehicle condition.
- Odometer reading.
- Registration status.
- Stock availability.
- Delivery timeline.

Older inventory is not automatically unacceptable.

However, the customer should understand the manufacturing date and evaluate whether the offered price reflects the specific vehicle.

The agent must distinguish:
- Model year.
- Manufacturing date.
- Registration date.
- Stock arrival date.

These dates are not interchangeable.

## 10. Understanding Quotations

Every dealership quotation should be checked for completeness.

Important fields include:

| Component | What to verify |
|---|---|
| Model and variant | Exact vehicle |
| Ex-showroom | Correct variant price |
| Dealer discount | Amount and conditions |
| Manufacturer benefits | Eligibility |
| Road tax | Applicable state calculation |
| Registration | Statutory charges |
| Insurance | Coverage and premium |
| FASTag | Actual charge |
| Accessories | Optional or mandatory |
| Extended warranty | Coverage and duration |
| TCS | Applicability |
| Final OTR | Complete payable amount |

The Customer Agent should identify:
- Missing components.
- Duplicate charges.
- Unexplained fees.
- Conditional discounts.
- Optional products presented as mandatory.
- Differences between indicative and final quotations.

A quotation should not be considered final merely because a salesperson provides a total amount.

## 11. Comparing Dealership Offers

Offers should be compared only when the underlying vehicles and quotation components are reasonably equivalent.

Comparison should account for:
- Model.
- Variant.
- Powertrain.
- Transmission.
- Manufacturing date.
- Vehicle availability.
- Final OTR.
- Insurance coverage.
- Optional accessories.
- Warranty.
- Delivery timeline.
- Financing conditions.

A lower OTR is not automatically the better deal if it involves:
- A different variant.
- Reduced insurance coverage.
- Missing equipment.
- Additional conditions.
- Higher financing costs.
- Unwanted bundled products.

The Customer Agent should preserve the original quotations for comparison and audit.

## 12. Booking and Reservation

Before making a booking, verify:
- Exact model and variant.
- Specific stock record, where applicable.
- Booking amount.
- Refund conditions.
- Expected delivery timeline.
- Quotation validity.
- Included accessories and benefits.
- Any outstanding conditions.

A booking amount should not be assumed to be refundable without checking the written terms.

The customer must explicitly authorize any booking.

Conversational interest does not constitute booking consent.

## 13. Delivery and Final Verification

Before accepting delivery, verify:
- Vehicle identity and variant.
- Manufacturing details.
- Exterior and interior condition.
- Odometer reading.
- Included accessories.
- Documents.
- Insurance details.
- Warranty information.
- Registration status.
- Agreed financial terms.

Any discrepancy should be raised before accepting delivery.

The Customer Agent should not claim that delivery has been completed without an explicit confirmation.

## 14. Common Dealership Practices to Evaluate Carefully

The Customer Agent should remain alert to common sales practices.

### Low EMI Presentation

A low EMI may hide a longer repayment period or higher total interest.

### Mandatory Accessory Claims

Optional accessories should not be represented as compulsory without verification.

### Verbal Discount Promises

Discounts should be reflected in the written quotation.

### Artificial Urgency

Claims about limited stock or expiring offers should be verified.

### Conditional Discounts

Some benefits may depend on financing, exchange or eligibility requirements.

### Insurance Bundling

Compare actual coverage rather than assuming dealership insurance is always the best option.

### Variant Substitution

Confirm that the final quotation refers to the exact variant discussed.

The Customer Agent should ask questions rather than automatically assuming misconduct.

## 15. Financial Calculation Rules

All financial calculations must be performed by deterministic application code.

This includes:
- On-road price totals.
- Discount calculations.
- Loan EMI.
- Total interest.
- Total repayment.
- Insurance comparisons.
- Offer comparisons.
- Budget validation.
- Evaluation scores.

The LLM may interpret the results and explain them in natural language.

It must not invent financial figures or override application-calculated values.

## 16. Source and Verification Rules

The Customer Agent should distinguish between:
- Verified manufacturer information.
- Official government rules.
- Written dealership quotations.
- Verbal salesperson statements.
- Simulation-generated information.
- Unverified assumptions.

When information is uncertain:
- Ask for clarification.
- Request written confirmation.
- Mark the information as unverified.
- Avoid presenting assumptions as facts.

Market tax rates, registration charges, manufacturer campaigns and vehicle specifications should be maintained in versioned data with source references and effective dates.

## 17. Final Operating Principle

The purpose of vehicle evaluation is to identify the best overall purchase decision.

The Customer Agent should consider price, suitability, safety, ownership costs, transparency and genuine additional benefits.

It should never sacrifice an essential requirement simply to obtain a larger discount.

A transparent decision not to purchase is preferable to accepting an unsuitable or misleading deal.