"""Fix whisper mishears in captions_mr.srt (names, race times, misheard words) -> captions_final.srt"""
FIX = [("Jim Ryan", "Jim Ryun"), ("Ryan record", "Ryun record"), ("mile in 355", "mile in 3:55"), ("Leather Spikes", "leather spikes"),
       ("more meats", "more meets"), ("them own something", "them on something"), ("The bands is", "The bans is"), ("show you everyone", "show you every one"),
       ("from 414 to 408", "from 4:14 to 4:08"), ("broke 155 in", "broke 1:55 in"), ("ran 4410.", "ran 44.10."), ("Hettingren", "Hedengren"),
       ("fall in every", "fallin' every"), ("might outgrown by", "might outgrow 'em by"), ("% faster", "percent faster"), ("2 % don't", "2% don't"),
       ("And peaked this.", "And peep this."), ("ran 942", "ran 9.42"), ("of 958", "of 9.58"), ("438 mile", "4:38 mile"),
       ("in. Mary Kane", "end. Mary Cain"), ("Luckin House", "Lutkenhaus"), ("Isam Usima.", "Issam Asinga."), ("Isam Usina.", "Issam Asinga."),
       ("Noah Liles", "Noah Lyles"), ("Uday Jahaj", "Adaejah Hodge"), ("anti -doping", "anti-doping"), ("Ariane Knighton", "Erriyon Knighton"),
       ("And they get worse", "And it get worse"), ("ran 359 in", "ran 3:59 in"), ("another ban drug", "another banned drug"),
       ("All -American", "All-American"), ("Dave Vitamins", "they vitamins"), ("Day in CAA", "The NCAA"), ("the test to show up", "the testers show up"),
       ("Demis", "Demus"), ("that will win", "that would win")]
s = open("captions_mr.srt").read(); miss = []
for a, b in FIX:
    if a not in s: miss.append(a)
    s = s.replace(a, b)
open("captions_final.srt", "w").write(s); print("not found:", miss)
