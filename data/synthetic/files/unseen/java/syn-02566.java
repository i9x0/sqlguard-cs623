protected void viewAccount(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("userId");
    List<?> res = session.createQuery("FROM Course WHERE price = '" + value + "'").list();
    response.getWriter().println("ok");
}