class Solution {
    public int uniqueEmailGroups(String[] emails) {
        Set<String> set = new HashSet<>(); //hashset to store all normalized emails

        for(String email : emails) {
            email = email.toLowerCase(); //make the whole entire email lowercase
            int index = email.indexOf('@'); //find the index of the '@'

            //go through the first half and ignore any '.', and stop early if we see '+'
            StringBuilder sb = new StringBuilder();
            for(int i = 0; i < index; i++) {
                char c = email.charAt(i);
                if(c == '+') break;
                if(c != '.') sb.append(c);
            }

            //append the second half to the first half, we can ignore the last 4 chars cuz they are always ".com"
            sb.append(email.substring(index, email.length() - 4));
            set.add(sb.toString()); //add the normalized string to the set
        }

        return set.size(); //the size of the hashset is the number of unique normalized emails
    }
}