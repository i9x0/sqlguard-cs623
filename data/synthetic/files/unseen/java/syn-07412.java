protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("q")[0];
    List<?> res = session.createQuery("FROM Order WHERE score = '" + input + "'").list();
    response.getWriter().println("ok");
}