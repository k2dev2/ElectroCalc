# ElectroCalc

حاسبة إلكترونيات تعليمية بالعربية والإنجليزية. افتح **index.html** في متصفح حديث، واختر الحاسبة ثم غيّر القيم والوحدات. تظهر النتيجة وخطوات الحل مباشرة. زر إعادة الضبط يعيد المثال داخل الوضع الحالي. على الجوال اسحب قائمة الحاسبات أفقيًا.

A bilingual, offline electronics calculator for students. Open **index.html** in a modern browser. No build, server, sign-in or network access required. Switch between Arabic and English without losing your inputs. Changing calculation modes may load a fresh example.

## Worked example | مثال

اختر قانون أوم ثم الجهد. أدخل 20 mA و600 Ω. يتحول التيار إلى 0.02 A، ثم يُحسب الجهد.

**V = I × R = 0.02 × 600 = 12 V**

## Calculators

| Tool | Supported calculations |
| --- | --- |
| Ohm's law | Voltage, current or resistance from two known quantities |
| Resistance | 2–8 resistors in series or parallel |
| Voltage divider | Unloaded output across the lower resistor R₂ |
| 555 timer | Standard astable frequency, high/low times and duty cycle, or monostable pulse width |
| Op-amp | Ideal inverting and non-inverting voltage gain |
| Base converter | Unsigned binary, octal, decimal and hexadecimal with place values and bit grouping |
| LED | Series resistance and resistor dissipation for a single LED |

## Assumptions

Use positive magnitudes and choose units before solving. Decimal inputs accept Arabic-Indic digits and a decimal point, comma or Arabic decimal separator. Do not use thousands separators. Base conversion accepts up to 128 digits without prefixes and uses BigInt. Other results use floating-point arithmetic with up to six significant digits displayed. The 555 calculation uses ln(2). Illustrations are conceptual symbols. Real components have tolerances and operating limits.

## Development

HTML, CSS, SVG and JavaScript live in index.html to keep the file portable. Edit solve() for circuit formulas, base() for number conversion and render() for controls. Arabic and English strings are separated by a vertical bar.

Optional browser tests with Python 3 and Playwright:

    python -m pip install playwright
    python -m playwright install chromium
    python test.py

To report an issue, include the calculator, selected mode, inputs, units, expected value and observed result. Contributions with a worked example and a regression test are welcome.

## License

MIT. See LICENSE.
