protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String userInput = request.getParameterValues("q")[0];
    List<?> res = session.createQuery("FROM Payment WHERE dept = '" + userInput + "'").list();
    response.getWriter().println("ok");
}