



homos_members= {
        frozenset({"sapir","hila"}): "lawful good",
        frozenset({"sapir", "shay el"}): "chaotic good",
        frozenset({"hila", "shay el"}): "",
        frozenset({"yair", "sapir"}): "they are doing serious business",
        frozenset({"yair", "hila"}): "they are plotting something misvious",
        frozenset({"yair", "shay el"}): "double the truoble",
        frozenset({"dana", "yair"}): "they are doing coding",
        frozenset({"dana", "sapir"}): "they drink a beer",
        frozenset({"dana", "hila"}): "planning marriage",
        frozenset({"dana", "shay el"}): "lustig helps shani with-baba is you!",
        frozenset({"ayal", "dana"}): "they are doing sport",
        frozenset({"ayal", "hila"}): "lior gets called liori!",
        frozenset({"ayal", "yair"}): "lior,how did you know?",
        frozenset({"ayal", "sapir"}): "listig",
        frozenset({"ayal", "shay el"}): "won ptakim!",
        frozenset({"orian", "ayal"}): "werewolf from mars",
        frozenset({"orian", "dana"}): "calling alush",
        frozenset({"orian", "yair"}): "eating sushi",
        frozenset({"orian", "hila"}): "psychology shit",
        frozenset({"orian", "shay el"}): "they are doing pilates",
        frozenset({"orian", "sapir"}): "they are doing pilates",
    }

erevtaki_members= {
        frozenset({"maya", "gil"}): "they are doing kids!",
        frozenset({"metuky", "gil"}): "they are doing magic",
        frozenset({"maya", "metuky"}): "metuky needs to buy maya milka",
        frozenset({"lustig", "gil"}): "binom of newton",
        frozenset({"lustig", "maya"}): "sherdone mammy?",
        frozenset({"lustig", "metuky"}): "green on black stuff",
        frozenset({"shani", "gil"}): "canceling newton 3 law",
        frozenset({"shani", "maya"}): "drink a beer",
        frozenset({"shani", "metuky"}): "they are planniing hatunaki`s",
        frozenset({"shani", "lustig"}): "lustig helps shani with-baba is you!",
        frozenset({"lior", "gil"}): "electricity company ants ants ants...",
        frozenset({"lior", "maya"}): "liori!",
        frozenset({"lior", "metuky"}): "lior,how did you know?",
        frozenset({"lior", "lustig"}): "listig",
        frozenset({"lior", "shani"}): "won ptakim!",
        frozenset({"ariel", "gil"}): "werewolf from mars",
        frozenset({"ariel", "maya"}): "calling alush",
        frozenset({"ariel", "metuky"}): "eating sushi a lots of sushi",
        frozenset({"ariel", "lustig"}): "they are doing photography",
        frozenset({"ariel", "shani"}): "they are doing pilates",
        frozenset({"ariel", "lior"}): "they are doing cheramics",
        frozenset({"noga", "gil"}): "pets gerev and bepin",
        frozenset({"noga", "maya"}): "watch a play together",
        frozenset({"noga", "metuky"}): "metuky brings noga cucumbers",
        frozenset({"noga", "lustig"}): "something high level",
        frozenset({"noga", "shani"}): "technion stuff",
        frozenset({"noga", "lior"}): "cooking someting sweet and gives it to orian",
        frozenset({"noga", "ariel"}): "reading and tea",
        frozenset({"shaked", "gil"}): "they are doing serious business",
        frozenset({"shaked", "maya"}): "watching a play",
        frozenset({"shaked", "metuky"}): "connecting to nature",
        frozenset({"shaked", "lustig"}): "beertymeety-party",
        frozenset({"shaked", "shani"}): "troublemakers in technion",
        frozenset({"shaked", "lior"}): "pets shulamit meow",
        frozenset({"shaked", "ariel"}): "go to party!",
        frozenset({"shaked", "noga"}): "looking for flowers or something",
        frozenset({"tal", "gil"}): "they are doing sport at electricity company",
        frozenset({"tal", "maya"}): "lesbian shitt",
        frozenset({"tal", "metuky"}): "getting married",
        frozenset({"tal", "lustig"}): "nightwalks",
        frozenset({"tal", "shani"}): "integrate functions",
        frozenset({"tal", "lior"}): "talks about life",
        frozenset({"tal", "ariel"}): "reading books",
        frozenset({"tal", "noga"}): "walking foxy in the park",
        frozenset({"tal", "shaked"}): "they are doing serious business",
        frozenset({"orian", "gil"}): "waiting for metuky to watch umineko",
        frozenset({"orian", "maya"}): "infinite and integrals roast",
        frozenset({"orian", "metuky"}): "watching umineko with gil",
        frozenset({"orian", "lustig"}): "git commit",
        frozenset({"orian", "shani"}): "going to gym",
        frozenset({"orian", "lior"}): "waiting for shani",
        frozenset({"orian", "ariel"}): "watching umineko",
        frozenset({"orian", "noga"}): "watching umineko",
        frozenset({"orian", "shaked"}): "salsa sauce",
        frozenset({"orian", "tal"}): "plotting a revenge",
        frozenset({"ayalon", "gil"}): "fun secret mission",
        frozenset({"ayalon", "maya"}): "they are going troublemaking",
        frozenset({"ayalon", "metuky"}): "they are doing hiking dudes",
        frozenset({"ayalon", "lustig"}): "kissing",
        frozenset({"ayalon", "shani"}): "shanialon",
        frozenset({"ayalon", "lior"}): "planning something big",
        frozenset({"ayalon", "ariel"}): "they are doing business",
        frozenset({"ayalon", "noga"}): "talks about life",
        frozenset({"ayalon", "shaked"}): "party all night",
        frozenset({"ayalon", "tal"}): "they are doing fun",
        frozenset({"ayalon", "orian"}): "False positive",
    }

def _normalize(name: str) -> str:
    return str(name).strip().lower()

def erev_taki(name1: str, name2: str) -> str:
    is_valid = False
    n1, n2 = _normalize(name1), _normalize(name2)
    is_valid = True
    if not n1 or not n2:
        return "please enter two names", is_valid
        is_valid = False
    if not isinstance(n1, str) or not isinstance(n2, str):
        return "names must be strings", is_valid
        is_valid = False
    if n1 == n2:
        return secret_ester_egg(n1, n2), is_valid

    return erevtaki_members.get(frozenset({n1, n2}), "sorry not an erev taki membership!") , is_valid


def secret_ester_egg(name1: str, name2: str) -> str:
    if name1 == "nadav" or name2 == "nadav":
        is_valid = True
        # Plane animation frames
        plane_animation = [
            "            ✈️",
            "          ✈️",
            "        ✈️",
            "      ✈️",
            "    ✈️",
            "  ✈️",
            "✈️",
            "\n🥊 Oh no! You unlock fight Nadav the Pilot! 🥊",
        ]
        return "\n".join(plane_animation) , is_valid
    if name1 == "lustig" or name2 == "lustig":
        is_valid = True
        # Toilet flush animation
        toilet_animation = [
            "🚽",
            "🚽💨",
            "🚽💨💨",
            "🚽💨💨💨",
            "💨💨💨",
            "💨💨",
            "💨",
            "",
            "\n🥊oh no! you got lustig`s procedure🥊",
        ]
        return "\n".join(toilet_animation) , is_valid
    return "sorry, no self-erev-taki allowed" , is_valid

