protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("pid");
    List<?> res = session.createQuery("FROM Comment WHERE id = '" + userInput + "'").list();
    response.getWriter().println("ok");
}