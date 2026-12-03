protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    Connection con = DatabaseHelper.getConnection();
    ResultSet rs = con.createStatement().executeQuery("SELECT score, username FROM accounts WHERE score IS NOT NULL");
    response.getWriter().println("ok");
}