# 短距剪切谱的常数修正

采用[应力二点速率 (1)](rate.md)、[质量谱与归一 (1)](projection.md)、[分离处守恒](../../stress/separated.md)及各自候选上游。记 $k_X(x)=\int M^3 e^{-M|x|}dD_X(M)$，系面内一份单位对称无迹切向应力的平面积分二点，$k_Q$ 同理。令
$$
     B=\pi\mathcal B_X/6,\qquad
       \mathcal B_X=\int_0^\infty r^4 b_X(r)\,dr,\qquad
       a_X(q)=D_X\!\left[\frac{q^2}{M^2+q^2}\right]\quad(q>0).
$$
$B<\infty$ 由[速率稿](rate.md)或[一阶调和矩 (1)](../length/short.md)。这里的 $a_X$ 是剪切谱积分，与[最优窗](window.md)的记号无关。对任意 $1<\nu<\min(a,2\alpha)$ 有
$$
 \boxed{\begin{aligned}
    \int_{\mathbb R}x^2\big(k_X(x)-k_Q(x)\big)\,dx&=-4B,\\
                    a_X(q)&=a_Q(q)-B+O(q^{1-\nu})
                                     &&(q\to\infty).
 \end{aligned}}                                                     \tag{1}
$$
$a_Q(q)$ 为正数乘 $q$，误差可取任意固定阶 $q\partial_q$ 导数。特别，
$$
 \boxed{\qquad
    \langle Z_q,\nu(q) Z\rangle=B/4+O(q^{1-\nu}) .
       \qquad}                                                      \tag{2}
$$
这里在 $\nu(q)$ 中的符号是正号，符号相反的 $B/4+o(1)$ 由[同号紫外核 (1)](limit.md)另加无原子得到。本页 (1)–(2) 不用无原子。

## 二阶局部张量

记 $C=C^X-C^Q$。原点附近的速率和无穷端的 $O(|x|^{-6})$ 给
$\int_{\mathbb R^3}|x|^2 |C(x)|\,dx<\infty$，故可定义二次齐次多项式
$$
                  L_{ij,kl}(p)=
                    \int_{\mathbb R^3}(p\cdot x)^2 C_{ij,kl}(x)\,dx .
$$
按守恒在球环上以 $(p\cdot x)^3$ 分部，内外球面项分别为 $O_p(r^{\nu-1})$ 和 $O_p(R^{-1})$。故 $p_i L_{ij,kl}(p)=0$，另一槽同理。对 $p\ne0$ 写 $\Pi=I-p p^t/|p|^2$。以稳定 $p$ 的 $O(2)$ 群分解横向张量，有
$$
       L_{ij,kl}=|p|^2\left[
          A\left(\frac{\Pi_{ik}\Pi_{jl}+\Pi_{il}\Pi_{jk}}2
                      -\frac{\Pi_{ij}\Pi_{kl}}2\right)
                            +C_0\Pi_{ij}\Pi_{kl}\right].
$$
$A,C_0$ 为常数。因 $L$ 是多项式，$p_i p_j p_k p_l/|p|^2$ 的系数必须为零，即 $C_0=-A/2$。对 $p=e_3$，第一份切向单位无迹配对为 $A$，双迹为 $4C_0=-2A$。后者按角度积分是 $4\pi\mathcal B_X/3$，因 $Q$ 的点迹分离二点为零。由此得 (1) 首式。这里在取两份应力之差后才作二次加权积分，未给单独的应力加上可调的局部多项式。

## 质量积分

直接积分可得
$$
       4a_X(q)=\int_{\mathbb R}\left[x^2-
                          \frac{2(1-\cos(qx))}{q^2}\right] k_X(x)\,dx .
$$
方括号非负，固定 $M$ 两项积分的差为 $4-4M^2/(M^2+q^2)$。$Q$ 的 $k_Q$ 正齐次于 $|x|^{-4}$ 的形式，故 $a_Q$ 线性。两式相减，余项的被积函数由
$C\min(x^2,q^{-2})|k_X(x)-k_Q(x)|$
控制。由[速率 (1)](rate.md)对平面坐标积分，$k_X-k_Q=O(|x|^{-4+\nu})$，且其任意固定阶 Euler 导数保持此界。对 $|x|\ge1$ 用共同的 $O(|x|^{-4})$。把积分按 $|x|=1/q$ 分开即有 (1) 末式。先换元 $qx=y$ 再取 $q\partial_q$，上盖不变。最后按[投影稿 (4)](projection.md#推出投影)
$$
        \langle Z_q,\nu(q) Z\rangle
                =\frac14(q\partial_q-1)a_X(q),
$$
证 (2)。

## 普通内积的相消

对[截断稿](front.md)的两份 $\xi_p^\sigma=Z_{\sigma Rp}$，不论符号，在正参数局部连同任意固定阶导数有
$$
        \langle \xi_p^\sigma,\xi_r^{\sigma'}\rangle
              =\langle v_{\sigma Rp}^Q,v_{\sigma' Rr}^Q\rangle
                              +O(R^{1-\nu}).                       \tag{3}
$$
事实上左侧为 $B+D_X[f(M/R)]$，其中
$$
              f(m)=\frac{pr(pr+\sigma\sigma' m^2)}
                               {(p^2+m^2)(r^2+m^2)} .
$$
按 (1) 的预解式展开，$D_X[f(M/R)]-D_Q[f(M/R)]=-B f(0)+O(R^{1-\nu})$。重合分母可用分差的积分式，或者先把分母乘积写成沿两个正参数平方之间平均的平方预解式，分子再化为一、二次预解式。$f(0)=1$ 恰好消去 $B$。这并不消去[高质量余能 (1)](mass.md)中的质量加权内积。
