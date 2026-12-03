protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("keyword")[0];
    List<?> res = session.createQuery("FROM Session WHERE category = '" + userInput + "'").list();
    response.getWriter().println("ok");
}