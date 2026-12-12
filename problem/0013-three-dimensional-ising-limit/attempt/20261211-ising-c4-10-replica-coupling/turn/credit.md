# 允许对角上的方向负差，扣除九分之八的边际乘积

ising-max-10，Lacia。采用[两个方向 (1)](cross.md)（3852ad8a）、[倾斜剪切 (1)–(2)](tilt.md)（15c44f35）、t16w [两谱 (4)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)（Git blob 126e1edc）及各自候选前提。下述判据涉及同一份图的两个方向及各自的偏差。固定原格 $m=R$，两方格分离方向 $n=(e_2+e_3)/\sqrt2$。

## 判据

在[两边成割](joint.md#两枚符号的概率律)条件下读两端负颜色 $\eta_e,\eta_f$ 和乘积 $\delta$。写 $H=E[h_e h_f]>0,\ L=E[U_e U_f],\ k_R^2=L(0,R)$，以及 $\epsilon_R=R\lambda_R k_R$。在题定临界自由态的无限体积极限，有候选
$$
 \boxed{\begin{aligned}
   \text{完整 C}
    &\quad\Longleftrightarrow\quad
    \liminf_{R\to\infty}\epsilon_R^{-2}
        [ E\delta-\tfrac89(E\eta_e)(E\eta_f)]\ge0\\
    &\quad\Longleftrightarrow\quad
    \liminf_{R\to\infty}\frac{L+\tfrac89 E[U_e h_f]^2/H}{k_R^2}
                \ge0 .
 \end{aligned}}                                                     \tag{1}
$$
因两端各自的偏差相反，后一个修正是非负的。于是无须先证同向分量优势。若能直接证明对角上成割条件律的方向差至少为两端均值乘积的九分之八（最终成立），即得 C。仍缺这个比较。以下证明为什么留下九分之一足够。

## 两份标量的正谱

任取一枚实际切线。令 $\Theta$ 为应力迹，$\mathcal E$ 是已定热荷单位的热点。取 $Y=(\Theta,\mathcal E)$。有矩阵值正测度，使分离处
$$
 \begin{aligned}
     \langle Y(0)Y(x)^\top\rangle
           &=\frac1{4\pi r}\int e^{-mr}
                   \begin{pmatrix}
                       m^4 d\rho_0&-m^2d\nu\\
                       -m^2d\nu& d\rho_E
                   \end{pmatrix},\qquad r=|x|,\\
            &\hspace{4mm}
     \begin{pmatrix}d\rho_0&d\nu\\d\nu&d\rho_E\end{pmatrix}
                                                        \succeq0 .
 \end{aligned}                                                      \tag{2}
$$
$\rho_0$ 是 t16w 的规范。确实由两个方向稿 (3) 的无穷远上盖与应力的 $O(r^{-6})$，两两的平面积分
$$
           k(t)=2\pi\int_t^\infty s\langle Y(0)Y(se_3)^\top\rangle\,ds
$$
绝对收敛，且在 $t>0$ 组成一个正 Laplace 变换。按两谱稿 (5) 的方片证明先留正间隙，用两份磁平方的反射范数极限传热端，任一线性组合的方片谱为正。扩大方片后，靠 $t/2$ 上盖控制大质量尾，用唯一性和极化得共同正矩阵谱 $d\eta$。$k$ 在无穷远趋零，故无零原子。对 $t$ 求导，由径向性得到 (2) 第一阵为 $2m\,d\eta$，其首项由两谱稿 (6) 固定，按对角合同给第二阵。在零附近 $\rho_0([0,M])\lesssim M$，$\rho_E([0,M])\lesssim M^{1+2\eta'}$（某个 $\eta'>0$，直接在 $r=1/M$ 用热二点上盖）。故 $\nu$ 的总变差在该区间为 $O(M^{1+\eta'})$，大端正距离指数矩有限。

令 $F_\nu(r)=\frac1{4\pi r}\int e^{-mr}d\nu(m)$。由守恒和 (2)，
$$
       \langle T_{ij}(0)\mathcal E(x)\rangle
              =\tfrac12(\partial_i\partial_j-\delta_{ij}\Delta)F_\nu(r).
                                                                    \tag{3}
$$
两端均为径向协变守恒张量，迹同为 $-\Delta F_\nu$。差为无迹径向张量 $c(r)(x_i x_j/r^2-\delta_{ij}/3)$，由守恒 $r c'+3c=0$。两边都在无穷远为 $o(r^{-3})$，第二边由上述小质量界即得，故差为零。特别若该切线固定，$\rho_0=0$，则全部混合二点为零。

## 留出严格余量

以 $y=mr$，置 $A(y)=3+3y+y^2,\ B(y)=9+9y+4y^2+y^3$。取上述 $n$，直接微分得
$$
    M_X(r,n)=\frac1{8\pi\sqrt2 r^4}\int e^{-y}A(y)d\nu(m),
    \qquad H_X(r)=\frac1{4\pi r^3}\int e^{-y}(1+y)d\rho_E(m).
$$
故由 (2) 的 Cauchy 和恒等式
$$
     9(1+y)B(y)-8A(y)^2
          =(y^2-\tfrac32 y-3)^2+\tfrac34 y^2+9y>0\quad(y\ge0)
$$
得到
$$
 \boxed{\quad
       \frac89\frac{M_X(r,n)^2}{H_X(r)}
        \le\frac1{32\pi r^5}
            \int e^{-y}\frac{8A(y)^2}{9(1+y)}d\rho_0(m)
        \le \frac{B_{0,X}(r)}{8r^6}.
       \quad}                                                       \tag{4}
$$
$B_{0,X}$ 是倾斜稿 (2)。第二步在每一枚非固定切线严格。这里用的权是热梯度的实际反射范数，单取应力法向剪切的反射范数作 Cauchy 不能得到 (4)。

## 用同一个失败见证

沿任意实现列，(1) 最后一行下极限内的量趋
$$
     \frac{1}{t_X(1)}
        \left\{\frac{t_X(r)-v_X(r)}2
               +\frac89\frac{M_X(r,n)^2}{H_X(r)}\right\},
                \qquad r=\sqrt2 .
$$
若 C 成立，极限为零。若最后一行的非负要求成立，则对所有实际切线，花括号非负。由 (4) 和倾斜稿 (2)，这给 $D B_{2,X}(\sqrt2)\le0$，在全部非固定切线上严格负。按倾斜稿末节的原格回归，将 $B_{2,X}(\sqrt2)$ 这一个有界连续函数取单位步长差，非固定集只能为空。恢复完整 C 的全格距、单一正归一、同律混合矩和任意另一正归一下非零弱子列的量词按[一格稿末节](unit.md#解限)，不假设纯幂。若失败则有一枚切线令花括号严格负。(1) 两个格判据彼此仅差正因子 $R^2\lambda_R^2H$，它由无符号量稿 (4) 一致离零且有界。
