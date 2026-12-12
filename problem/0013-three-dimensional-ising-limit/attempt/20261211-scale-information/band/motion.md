# 移动基态的代价及真实横向缩放公式

ising-04，Lacia。采用 [弱镜奇管 (1)–(2)](ground.md)、[折线 (1)–(5)](bend.md) 的模型和候选输入。三维最近邻单位耦合精确临界零场自由态，$X$ 任一实际切线。$u(x,y)$ 是光滑紧支实横窗，关于 $x=0$ 镜奇，范数在 [基态稿](ground.md) 的小球内。则
$$
 \boxed{\quad
     -p(u)-p'(u)[y\partial_y u]
       =\int_0^\infty t^2\operatorname{Cov}^u
                \big(X_0(\partial_y u),X_t(\partial_y u)\big)\,dt
       =2\|H_u^{-1/2}\chi\|^2 .
       \quad}                                                       \tag{1}
$$
即横向的变化可在同一静态实管内计算。若 $u$ 关于两张正交横镜均为奇，交换 $x,y$ 后亦成立。特别可同时读两根横轴的真实伸缩导数。

记 $p_v=\sqrt{1+v^2}\,p(u(x,\sqrt{1+v^2}\,y))$。在 [折线 (1)–(3)](bend.md) 已有
$$
       p_v\le p(u),\qquad
       \lim_{v\to0}\frac{p(u)-p_v}{v^2}\ge\|H_u^{-1/2}\chi\|^2 .
$$
本页证明对每个 $v\in\mathbb R$ 有反向的全局上盖
$$
            \boxed{\qquad
                    p(u)-p_v\le v^2\|H_u^{-1/2}\chi\|^2 .
                   \qquad}                                        \tag{2}
$$
(1) 随即成立。只要求 (2) 右端换成 $v^2 D_y(u)/2$ 时，用 [单轴凸性 (1)](axis.md) 即可。以下证明的关键是上盖中先放入 (1) 右端的真实协方差，而不预设两者相等。

## 静态的一步熵增

以下记 $H=H_u,\psi=\psi_u$。$H\ge0$，$\psi>0$ 几乎处处，$\|\psi\|_2=1$，$H\psi=0$。对 $w\ge0$ 平方可积和 $\epsilon>0$ 写
$$
 \begin{aligned}
        f(r)&=\log(r+\epsilon),&
        k(r)&=f(r)-\tfrac12 r f'(r),\\
        L(w)&=\int\psi^2 f(w/\psi)\,d\pi,&
        Z(w)&=\psi k(w/\psi).
 \end{aligned}
$$
这里 $\epsilon$ 固定，$Z$ 对 $w$ 在二次范数中 Lipschitz，因为 $|k'|\le1/\epsilon$。有
$$
          L(e^{-\delta H}w)-L(w)
                   \ \ge\ \int_0^\delta
                         \|H^{1/2} Z(e^{-sH}w)\|^2\,ds .            \tag{3}
$$
证明用基态变换。$\psi^{-1}e^{-sH}\psi$ 在 $\psi^2 d\pi$ 下保正、保常量、自伴，所以是对称 Markov 半群。令其非负生成元为 $A$。对 $s>0$，$r=\psi^{-1}e^{-sH}w$ 在 $A$ 的算子域，左侧积分前的时间导数等于 $-\langle f'(r),A r\rangle$。对任意 $a,b\ge0$，
$$
       -(f'(a)-f'(b))(a-b)
                          \ge (k(a)-k(b))^2 ,
$$
因 $0\le k'(r)=(2r+\epsilon)/(2(r+\epsilon)^2)
                       \le\sqrt{-f''(r)}$，再用 Cauchy。将标量不等式对可逆两时刻表积分，除以两倍时间差，送差至零即得时间导数至少 $\|A^{1/2}k(r)\|^2$。用 $s\downarrow0$ 时 $L$ 的连续性得到 (3)。

## 横向位移

横向单位平移群为 $U_d$，$\chi=\partial_d|_0 U_d\psi$。对任意非负 $\|w\|_2\le1$，一致有
$$
          L(U_{-d}w)-L(w)=2d\langle\chi,Z(w)\rangle+o_\epsilon(|d|).
                                                                    \tag{4}
$$
由 $\pi$ 的平移不变性，只需把 $L$ 中的 $\psi$ 换成 $U_d\psi$。被积函数 $a^2 f(b/a)$ 在 $a>0,b\ge0$ 对 $a$ 的导数为 $2a k(b/a)$。在 $a=0$ 延为零且导数也延为零。对 $\|b\|_2\le1$，这个导数作为二次空间向量随 $a$ 连续，连续模可取一致。具体地 $k(r)$ 的模至多 $C_\epsilon(1+\sqrt r)$，$r k'(r)$ 有界。故标量微分积分给
$$
  |a k(b/a)-a' k(b/a')|
           \le C_\epsilon\big(|a-a'|+\sqrt{b|a-a'|}\big).
$$
取二次范数、用 Cauchy 即可。代入 $U_d\psi=\psi+d\chi+o(|d|)$ 得 (4)。

## 分片搬运

固定 $v,L$，令 $\delta=L/m$，取
$$
         w_0=\psi,\quad g_j=e^{-\delta H}w_j,\quad
         w_{j+1}=U_{-v\delta}g_j,\qquad 0\le j<m .
$$
每步均非负，范数至多一。由 (3)、(4) 逐步相加得
$$
 \begin{aligned}
  L(w_m)-L(\psi)
     \ \ge\ &\sum_{j=0}^{m-1}\int_0^\delta
                 \|H^{1/2}Z(e^{-sH}w_j)\|^2\,ds \\
             &+2v\sum_{j=0}^{m-1}\delta\,\langle\chi,Z(g_j)\rangle
                 +o(1).
 \end{aligned}
$$
这里 $L(\cdot)$ 是上节的熵函数，单独的 $L$ 表时段长度。第二行可把 $\delta Z(g_j)$ 换成 $\int_0^\delta Z(e^{-sH}w_j)\,ds$，总误差趋零。事实上谱定理给
$$
      \|e^{-sH}w_j-g_j\|^2
        \le\|w_j\|^2-\|g_j\|^2=\|w_j\|^2-\|w_{j+1}\|^2 .
$$
所以误差至多 $C_{\epsilon,v,\chi} \sqrt{L\delta}$。将两行放在同一积分内，按 [折线 (5)](bend.md) 已有 $H^{-1/2}\chi$ 的范数有限，配方得
$$
                 L(w_m)-L(\psi)\ge
                      -L v^2\|H^{-1/2}\chi\|^2+o(1).
$$
由 Jensen，$L(w_m)\le\log(\langle\psi,w_m\rangle+\epsilon)$，且 $L(\psi)=\log(1+\epsilon)$。先送 $m\to\infty$，再送 $\epsilon\downarrow0$，得到
$$
            \liminf_{m\to\infty}\log\langle\psi,w_m\rangle
                              \ge -L v^2\|H^{-1/2}\chi\|^2 .        \tag{5}
$$
本证明只移动**势的坐标和末向量**，没有在每一步同时平移全部未来真实场。

## 首末向量的费用

将各平移移到左侧，$\langle\psi,w_m\rangle$ 就是实分片管 $u_{v\delta\lfloor t/\delta\rfloor}$ 在 $0\le t<L$ 的配分乘 $e^{-Lp(u)}$，两端向量取 $\psi,U_{vL}\psi$。在中央段外再接长 $N$ 的两段静态实管，左横窗 $u$、右横窗 $u_{vL}$，并先以 $\Omega$ 为两端。记三段合配分为 $Z_{\rm all}$，只留中央势为 $Z_{\rm mid}$，撤去中央势保留两外段为 $Z_{\rm out}$。由 [实管上盖 (3)](ground.md) 对中央势与两外段势分别积分，
$$
 \left|\log Z_{\rm all}-\log Z_{\rm mid}-\log Z_{\rm out}\right|
       \le C_u\int_0^L\!\left[\int_{-\infty}^0+\int_L^\infty\right]
                       (1+|t-s|)^{-2a}\,ds\,dt
             \le C'_u (1+L)^{2-2a}.                               \tag{6}
$$
这里 $1/2<a<1$，常数不依赖 $N,m$，横窗可各自平移。将 $Z_{\rm all}, Z_{\rm out}$ 均乘 $e^{-2Np(u)}$ 再送 $N\to\infty$。按 [基态 (1)](ground.md)，前者给 $c_u^2 e^{Lp(u)}\langle\psi,w_m\rangle$，后者给
$c_u^2\langle U_{vL}\psi,e^{-LD}\psi\rangle\le c_u^2$。
因此
$$
          Lp(u)+\log\langle\psi,w_m\rangle
                          \le \log Z_{\rm mid} + C'_u(1+L)^{2-2a}.
$$
固定 $L$，分片趋细时中央实压强收敛到真正直线段压强，由 (3) 及横窗连续平移。代入 (5)，再除以 $L$ 并送 $L\to\infty$，即得 (2)。

**依赖核对。** 上述分片次序先静态演化后移动，在能量积分末端比较同一步的 $g_j$ 即可。不要求原面谱锥。用到的原面信息只有可逆 Markov 性、强连续平移和前两稿所列实管输入。
