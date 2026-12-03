protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("q")[0];
    List<?> res = session.createQuery("FROM Session WHERE email = '" + userInput + "'").list();
    response.getWriter().println("ok");
}