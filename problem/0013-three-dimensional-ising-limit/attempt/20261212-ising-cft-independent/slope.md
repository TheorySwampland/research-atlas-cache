# 升温质量的热导数严格为正

采用[极点解析 (1)–(4)](pole.md)、[变温热差 (1)](response.md)及其输入。对任意 $I\Subset(0,\infty)$，
$$
                \boxed{\qquad
                 0<c_I\le m_X'(t)\le C_I\qquad(t\in I).
                          \qquad}
 \tag{1}
$$
$X$ 为同一条实际磁切线，温度单位 $\beta_R(t)=\beta_c-t\lambda_R/(3R^3)$。在采用[尺度链式关系 (5)–(6)](limit.md)的单位时，还得
$$
       c\le \frac{t m_X'(t)}{m_X(t)}\le C
                              \qquad (0<t<\infty)
 \tag{2}
$$
若所用输入在全部定倍换尺切线上一致。(1) 的严格性来自格点二腿行列式，未假定热维数存在。

## 两端各作平面积分

记 $l=\lfloor R\rfloor$，格上未缩放二点为 $G_t$，
$$
              U_R(k)=\frac{u_R^2}{R^2}
                       \sum_{z\in\mathbb Z^2}G_t(0,(k,z)).
$$
把时间坐标写在前面。取 $\psi$ 如[极点稿 (2)](pole.md)，令
$$
 \begin{aligned}
      b_{R,j}&=\frac1R\sum_i \psi(i/R) U_R(jl-i),\\
      a_{R,n}&=\frac1{R^2}\sum_{i,i'}\psi(i/R)\psi(i'/R)
                                              U_R(nl+i'-i).
 \end{aligned}
$$
对固定整数 $j,n\ge1$ 及实 $t$，两者分别趋于
$$
            b_j=\int b_\psi(\mu)e^{-\mu j}\,d\rho_t(\mu),
               \qquad a_n=\int b_\psi(\mu)^2e^{-\mu n}\,d\rho_t(\mu).
 \tag{3}
$$
第二式由[同列平面积分](analytic.md)或[谱稿 (4)](shell.md)。第一式也可先插入一枚宽度 $\epsilon$ 的时间概率窗，移动卷积至已有窗一侧，误差由 $\psi$ 的连续性及时间紧段的 $U_R$ 行和上盖控制。随后送 $\epsilon\downarrow0$。这些结论只用一个固定参考坐标轴。

令 $J\ge4$，$n>2J$，$t_1<t_2$ 位于 $I$ 中。下证
$$
       a_n(t_1)-a_n(t_2)
         \ \ge\ c_I\int_{t_1}^{t_2}
           \sum_{j=J}^{n-J-1}
                 |b_j b_{n-j-1}-b_{j+1} b_{n-j}|\,dt .
 \tag{4}
$$
先在格点有限自由盒。取两端 $x=(i,0)$、$y=(nl+i',z)$，探针权非零。对每个 $j$ 和横向**每一个格点** $w$，取 $p=(jl,w)$、$p'=((j+1)l,w)$，以其中点为心取半宽 $l/20$ 中心盒 $D_{j,w}$，两磁端在其 $0.9l$ 缓冲外。由[热键比较 (1)](response.md)及[行列式](cell.md#行列式的来源)，在 $-\partial_t G_t(x,y)$ 中这些中心键的贡献至少
$$
           c q_R^{-1}|G_t(x,p)G_t(y,p')-G_t(x,p')G_t(y,p)|.
$$
各 $j$ 的盒纵向不交，横向每键至多出现 $C R^2$ 次。因此对全部 $j,w$ 加和后乘上 $c/R^2$ 仍是下界。先在有限体只保留固定有限组 $w,z$，在实段积分后耗尽，用 Fatou；再送两横向范围至全平面。左侧 $G$ 的差均非负。乘上 $u_R^2/R^2$ 求和 $z$，再对 $i,i'$ 取窗权。每个 $j$ 先把绝对值移到和式外，则行列式内两项恰分解为横向行和之积。连同重叠补偿，系数为 $c/(q_R u_R^2)$，一致离零。故得 (4) 的格上版本。由 (3) 和 Fatou 再送 $R$ 即证 (4)。

## 取孤立极点

$b_j=b_\psi(m)A e^{-m j}+O_I(e^{-(m+\delta)j})$。代入 (4)，主项行列式为
$$
                 b_\psi(m)^2 A^2(e^m-e^{-m})e^{-mn}.
$$
其系数在 $I$ 上有统一正下界。误差至多 $C_I e^{-\delta J}e^{-mn}$，先取固定的 $J$ 充分大。因此在整个紧段内部，
$$
              -a_n'(t)\ge c_I(n-2J)e^{-m(t)n}
$$
对 $n>2J$ 成立，用解析性和积分式右侧的连续下盖。除以 $n e^{-mn}$，再用[极点稿 (4)](pole.md)的导数余项，得到 $B(t)m'(t)\ge c_I$，即 (1)。上盖来自解析性和紧性。可预先扩大紧段处理端点。

在全部换尺切线上，(1) 的常数若可统一，取固定 $\sigma>0$ 后对
$$
        m_{X^{[\sigma]}}(t\,\sigma^3/L_X(\sigma))
                                    =\sigma m_X(t)
$$
两侧求导。$t m'_X(t)/m_X(t)$ 在此换尺下不变。取 $\sigma$ 将输入移到一，可行性见[尺度关系](limit.md#由热臂直接得到的尺度关系)，得 (2)。特别在同一切线内，可用正质量代替正热参数作为实解析坐标。不同切线间尚未证明该坐标已固定全部读数。
