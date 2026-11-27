from ace_coding_pattern_py import main


def test_main_prints_greeting(capsys):
    main()
    assert capsys.readouterr().out.strip() == "Hello from ace-coding-pattern-py!!"