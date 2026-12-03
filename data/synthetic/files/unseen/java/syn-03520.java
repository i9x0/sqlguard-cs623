protected void userProfile(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String input = request.getParameterValues("term")[0];
    List<?> res = session.createQuery("FROM Post WHERE username = '" + input + "'").list();
    response.getWriter().println("ok");
}