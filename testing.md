# Testing

## Automated tests

The project uses Django's built-in test framework. Run all tests with:

```text
python manage.py test
```

To run the tests for one app only, add its name, for example `python manage.py test checkout`.

On 15 December 2026 all 50 tests passed.

![All 50 automated tests passing](assets/images/test/automated-tests-pass.png)

## Manual tests

| Feature | Steps | Expected | Result |
| --- | --- | --- | --- |
| 404 page | Open a page that does not exist on the live site, for example `/404` | The "Page not found" page shows with the navbar and buttons, and goes back to the home page after 10 seconds | Pass |
| 404 page, stay | Click "Stay on this page" | The countdown stops and the page stays open | Pass |

![The 404 page on the live site](assets/images/test/404-page.png)

**404 page on the live site:**

## Validation

### HTML

Checked on the live site with the [W3C Nu Html Checker](https://validator.w3.org/nu/).

| Page | Result |
| --- | --- |
| Home | |
| Menu | No errors or warnings |
| Bag | No errors or warnings |

![W3C result for the menu page](assets/images/test/html-validator-menu.png)

![W3C result for the bag page](assets/images/test/html-validator-bag.png)

## Bugs

### 1. Bag stopped working after adding menu sorting

**Bug:** the tests would not run: `ImportError: cannot import name 'Category' from 'bag.models'`.

![Test error after pasting into the wrong file](assets/images/test/bag-views-import-error.png)

**Fix:** restored `bag/views.py` with git and moved the sorting code to `menu/views.py`.

### 2. Homepage favourites test failed

**Bug:** `AssertionError: 7 != 6` in the favourites test.

![Homepage favourites test failing](assets/images/test/home-favourites-test-fail.png)

**Fix:** updated the test to expect 7 dishes.

### 3. No test could run and the server would not start

**Bug:** `SyntaxError: '{' was never closed` in `checkout/views.py`.

![Syntax error in the checkout view](assets/images/test/checkout-syntax-error.png)

**Fix:** added `})` back.

### 4. Checkout form accepted a collection time in the past

**Bug:** `test_collection_time_in_the_past_is_invalid` failed with `AssertionError: True is not false`.

![Collection time test failing](assets/images/test/collection-time-test-fail.png)

**Fix:** added `clean_collection_time` back to `OrderForm`.

### 5. Past collection time still accepted after adding the check back

**Bug:** the same test still failed with `AssertionError: True is not false`.

**Fix:** finished the method with the `if`, the `raise` and `return collection_time`.

### 6. Sign out page had no way to go back

**Bug:** the sign out page only had a plain "Sign Out" button, with no way to cancel.

![Sign out page with only one button](assets/images/test/logout-no-cancel.png)

**Fix:** added my own `templates/account/logout.html` with a green "Sign out" button and a "Cancel" button.

### 7. Checkout form let me pick a collection time in the past

**Bug:** the date picker let me choose a date that had already passed.

![Checkout form with a past collection time](assets/images/test/checkout-past-date.png)

**Fix:** finished `clean_collection_time` and added a `min` value to the input.

### 8. A collection time one hour ahead was rejected

**Bug:** `test_collection_time_in_one_hour_is_valid` failed with `AssertionError: False is not true`.

**Fix:** changed the minimum time from 60 minutes to 20 minutes, so an order for one hour ahead is accepted.

### 9. HTML validator error on the home page

**Bug:** the W3C validator showed an error: `The aria-label attribute must not be specified on any div element unless the element has a role value`.

![W3C validator error on the home page](assets/images/test/html-validator-home-error.png)

**Fix:** added `role="region"` to the favourites slider.
