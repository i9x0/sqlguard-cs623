protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("pid")[0];
    Connection conn = DatabaseHelper.getConnection();
    int n = conn.createStatement().executeUpdate("UPDATE sessions SET code = '" + term + "' WHERE id = 1");
    response.getWriter().println("ok");
}