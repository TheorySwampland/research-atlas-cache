# 单个磁窗经过粗字母的条件期望

ising-c4-02，Lacia。候选稿。使用[后验稿](posterior.md)的输入和记号，另用 t13s 的[有号图样投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[磁方向局部读数 (2)–(3)](../../20261211-tangent-uniqueness/transport/local.md)。所有格宽 $s$ 都在同一题定无限体积自由态上。下标 $s$ 同时指定本层的允许报告核。

## 远端磁系数

写 $H_i=H(A_i)$ 为细字母保留的奇位，$g_s^2=G(0,se_1)$。对奇的局部字母读数 $V$ 令
$$
          l_s(V)=g_s\lim_{|y|\to\infty}
                \frac{E[V\sigma_y]}{G(0,y)},\qquad
          \lambda_s(V)=l_s(V)/l_s(H_0).
$$
有 $0<c\le l_s(H_0)\le C$，见[允许核的磁响应 (3)](../../20261211-ising-c4-07-radial-comparison/channel/letter.md)。若 $V$ 只读 $Q_m$，则 $|l_s(V)|\le C(1+m)^\beta\|V\|_\infty$，因为可在宽 $C(1+m)s$ 使用有号投影。故对每个 $u>0$，$l_s,\lambda_s$ 一致有界地作用于 $\mathcal A_u$ 的奇部。仍等于原极限，因距 $|y|/2$ 以上的局部尾项指数小，而以下各项的有号投影估计可按多项式乘指数尾求和。具体在 $|y|\ge C(1+m)s$ 时，令 $V'=V-l_s(V)B_s/g_s$，$B_s$ 为本胞自旋平均。给定以原点为心半径 $|y|/4$ 的盒外以后，
$$
     \|E[V'\mid\text{盒外}]\|_\infty
        \le C(1+m)^C(s/|y|)^\eta (g_{|y|}/g_s)\|V\|_\infty
$$
对某个 $\eta>0$ 成立，因 $l_s(V')=0$。另一端单站磁腿同样在自身 $|y|/4$ 盒外投影，得 $O(g_{|y|})$，两次替换精确。对所有固定 $m$ 而言余项除 $G(0,y)/g_s$ 后趋零，且有可和的逐项上盖。各非整数长度的 $g$ 取整，方向比较采用上游的固定倍率界。

两个推论。

* 在 $|z|=R$ 足够大时，一致于实际报告核和格宽，
$$
 \left|\lambda_s(V)-
        \frac{\nu(V H_z)}{\nu(H_0 H_z)}\right|
       \le C_u R^{-\eta'}\|V\|_u,\qquad
             \nu(H_0 H_z)\ge c (g_{Rs}/g_s)^2 ,                    \tag{1}
$$
    其中 $\eta'>0$。先对 $m<R/C$ 的局部项，把 $V-\lambda_s(V)H_0$ 在半径 $Rs/4$ 的盒上作上述投影，$H_z$ 在自己的盒上有普通磁上盖 $C g_{Rs}/g_s$。更远的项用指数尾。分母下界用同一证明逐个把 $H$ 换成 $l_s(H_0) B_s/g_s$ 的相应平移，误差至多 $C R^{-\eta'}(g_{Rs}/g_s)^2$。两格胞自旋平均间的二点有固定倍率下界。
* 若实际条件比状态 $q$ 充分接近一枚图表中的固定点 $Q_*$，则存在固定有界泛函 $\lambda_*$，使 $\|\lambda_s-\lambda_*\|_{\mathcal A_u^*}$ 任意小。这里 $\lambda_*$ 限于奇部，且 $\lambda_*(H_0)=1$。确实用 (1) 先选固定大 $R$，分母下界正。由[固定点稿 (3)](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)，有限字母记录的概率随实际 $q\to Q_*$ 收敛。对 $\|V\|_u\le1$ 可一致截尾至有限记录，故 (1) 的商对固定 $R$ 作为泛函收敛。再令 $R\to\infty$，得到与逼近列无关的 $\lambda_*$。不要求未除以 $l_s(H_0)$ 的磁系数单独连续。

## 保留胞内坐标

取
$$
 \mathcal V_u=\mathcal L\!\left(C^1([0,1]^3),\mathcal A_u^{\rm odd}\right),
       \qquad H(\chi)=\chi(0)H_0 .
$$
此处 $\mathcal L$ 表有界实线性映射，$C^1$ 用函数和一阶导数上确界的和。系数 $l_s(V),\lambda_s(V),\lambda_*(V)$ 指对 $V(1)$ 求值。对 $i\in[0,B)^3\cap\mathbb Z^3$ 写 $\chi_i(x)=\chi((i+x)/B)$，$\theta_i$ 表把细字母读数平移到 $i$。定义
$$
         (L_qV)(\chi)
             = P_q\left[B^{-3}\sum_i\theta_i V(\chi_i)\right] .
$$
它是从细层 $\mathcal V_u$ 到粗层同一空间的有界算子，$u>0$ 足够小。$L_q$ 对 $q$ 在[后验稿 (3)](posterior.md)的球内 Lipschitz，常数可依赖 $B,u$。应用该稿逐项估计时，$Q_m+i$ 所涉及的粗胞数及半径仍按 $C(1+m/B)^3$ 和 $C+m/B$ 上盖。不必在细层范数中支付平移整个 $i$ 的指数代价。

记 $r_s=g_{Bs}/g_s$。有精确关系
$$
                 l_{Bs}(L_qV)= r_s l_s(V).                         \tag{2}
$$
在 $\chi=1$ 时每个细读数都是 $V(1)$ 的平移。取固定 $s,B$ 和有限局部读数，乘以远处 $\sigma_y$。给定全部粗字母后，条件协方差由[后验稿的隐藏边界外忆界](posterior.md)至多 $C_{s,B,V}e^{-c\sqrt{|y|/(Bs)}}$，可在两处中间先给定隐藏边界。它除以 $G(0,y)$ 仍趋零。故作条件期望前后远端磁系数相同。有限平移不改变该系数，使用固定平移的二点比趋一，见 t13s 局部读数稿。乘以两种长度单位即得 (2)。指数局部读数可用上节局部项分解后逐项求和，因 $L_q$ 的上述逐项界与 $l_{Bs}$ 的一致有界性保证绝对收敛。

## 相对于磁方向的幂收缩

存在 $\epsilon>0$ 和固定小 $u>0$，使得对所有充分大的 $B$ 及实际步骤，
$$
 \begin{split}
       \|L_q V\|_{\mathcal V_u}
                 &\le C_u r_s B^\kappa\|V\|_{\mathcal V_u},\\
       \|L_q V\|_{\mathcal V_u}
                 &\le C_u r_s B^{-\epsilon}\|V\|_{\mathcal V_u}
                          \qquad(l_s(V)=0).                        \tag{3}
 \end{split}
$$
可选 $0<4\kappa<\epsilon$。以下给出细节。

先令 $\|V\|_{\mathcal V_u}\le1$，$\|\chi\|_{C^1}\le1$。将 $\chi_i$ 换成常数 $\chi(i/B)$，未投影读数的上确界误差为 $O(B^{-1})$。对于常数窗输入，局部读数稿的均方估计给
$$
 \left\|B^{-3}\sum_i\chi(i/B)\theta_i
               \big(V(1)-l_s(V)B_s/g_s\big)\right\|_2
                      \le C_u r_s B^{-\eta_0}                    \tag{4}
$$
对某个 $\eta_0>0$，可使其小于 $1-\beta$。这里本胞指示截断无须光滑。确实先按 $Q_m$ 分项，各项的远端零系数余量在两细胞距离 $d>C(1+m)$ 时，按第一节的两端投影，协方差至多
$$
                 C(1+m)^C d^{-2\eta}(g_{ds}/g_s)^2
$$
乘该项上确界的平方。较近的配对用二次范数，仍只有 $m$ 的多项式损失。对 $d\le C B$ 求和，利用 $g_{ds}/g_{Bs}\le C(B/d)^\beta$，选 $2\eta_0+2\beta<3$ 及 $\eta_0\le\eta$ 即得 (4)。每项多项式可由 $Q_m$ 分解的指数尾支付。未扣除的磁平均二次范数至多 $C r_s$，用二点上界直接求和。

再把 (4) 在 $P_q$ 下的二次范数换为输出上确界。若细读数只依赖以本粗胞为中心的固定圈粗胞内的原自旋及细字母，则
$$
                \|E[G\mid a]\|_\infty \le C E|G| .                 \tag{5}
$$
常数只依赖圈数。去掉固定更大圈内的粗报告，条件密度放大至多该圈各个粗报告概率下界倒数的乘积。余下粗报告与本地记录之间有固定比例缓冲，由分离比较即可。可先只给定有限粗记录再取极限。因 $V(1)$ 的 $m>B$ 部分在原上确界中指数小，对 (4) 的局部和使用 (5) 即可。若总磁系数零，局部和的系数也只剩指数小，扣除的原磁平均用二次范数处理。故对 $L_q V$ 有输出上确界 $C_u r_s$，零系数时有 $C_u r_s B^{-\eta_0}$。

最后对 $L_qV$ 的输出坐标有与 $B$ 无关的较强尾界
$$
              \operatorname{osc}_n (L_q V)(\chi)\le C_u e^{-c n}
$$
其中 $c>0$ 与足够小的 $u$ 无关，$B$ 的门槛可依赖 $u$。确实对 $n\ge4$，细层截至半径 $Bn/4$，余项 $C_u e^{-uBn/4}$。其余项由[后验稿 (2)](posterior.md)的 $j=0$ 在距离 $\gtrsim n$ 上使用，只有 $n$ 的多项式。对这个指数尾与上确界取几何插值，输出 $\|\cdot\|_u$ 界至多是相应上确界的 $1-2u/c$ 次幂乘 $C_u$。由 $r_s\ge c' B^{-\beta}$，先取 $u$ 充分小，再取 $B$ 大即得 (3)，例如可取 $\epsilon=\eta_0/2$ 与 $\kappa=\eta_0/16$。

## 固定一枚线性归一化

固定 $B$ 足够大，并在固定点 $Q_*$ 附近取一个小球，保证各输入与输出的实际 $\lambda_s,\lambda_{Bs}$ 均充分接近 $\lambda_*$。邻域现在可以依赖 $B$。取常数 $M$ 足够大，在闭集
$$
           \mathcal C=\{V:\lambda_*(V)=1,\
                    \|V\|_{\mathcal V_u}\le M B^\kappa\}
$$
上设
$$
           a_q(V)=\lambda_*(L_qV),\qquad
           \mathcal N_q(V)=L_qV/a_q(V).
$$
则 $H\in\mathcal C$，$a_q(V)\asymp r_s>0$，$\mathcal N_q$ 把 $\mathcal C$ 送入自身。确实 $\lambda_s(V)=1+o(1)$，由 (2)，
$$
 \lambda_{Bs}(L_q V)
       =r_s \frac{l_s(H_0)}{l_{Bs}(H_0)}\,\lambda_s(V).
$$
$\lambda_*$ 代替左边的误差由 (3) 及邻域充分小压至 $o(1)r_s$。这里 $o(1)$ 指固定 $B,M$ 后缩小邻域。写 $V=\lambda_s(V)H+V^\perp$，对 $V^\perp$ 用 (3) 第二式，即得
$$
           \|\mathcal N_q(V)\|\le C_u B^\kappa
                                    + C_u B^{-\epsilon} M B^\kappa .
$$
常数不依赖 $M$。先取 $M$ 再取 $B$ 即可。

对 $V,W\in\mathcal C$，置 $Z=V-\lambda_s(V)W/\lambda_s(W)$。则 $l_s(Z)=0$ 且 $\|Z\|\le C_u M B^\kappa\|V-W\|$。精确相减给
$$
        \mathcal N_q(V)-\mathcal N_q(W)=
           \frac{L_q Z-\mathcal N_q(W)\lambda_*(L_q Z)}{a_q(V)} .
$$
故由 (3)，其 Lipschitz 常数至多 $C_{u,M} B^{2\kappa-\epsilon}$，取 $B$ 足够大使之不超过 $1/2$。对 $q$ 的 Lipschitz 界可依赖 $B$，由 $L_q$ 的实参数估计与分母下界即可得到。$\log a_q(V)$ 对两个变量同样 Lipschitz。

## 原格段上的总变化

记 $s_j=s_0B^j$，$q_j$ 为对应真实层。在上述小球中取任意有限段 $q_0,\ldots,q_N$。设置
$$
            V_0=H,\qquad a_j=a_{q_j}(V_j),\qquad
            V_{j+1}=\mathcal N_{q_j}(V_j) .
$$
则
$$
 \begin{split}
 \sum_{j<N}\|V_{j+1}-V_j\|
    +\sum_{j<N-1}|\log a_{j+1}-\log a_j|
      &\le C_B\left(1+\sum_{j<N}\delta_j\right),\\
 \prod_{i=l}^{j-1}a_i
      &=\frac{g_{s_j}}{g_{s_l}}\,
              \frac{l_{s_l}(V_l)}{l_{s_j}(V_j)}
                            \asymp \frac{g_{s_j}}{g_{s_l}} .         \tag{6}
 \end{split}
$$
首式把 $\|V_{j+2}-V_{j+1}\|\le\frac12\|V_{j+1}-V_j\|+C_B\delta_j$ 求和。次式由 (2) 逐项相乘，$\lambda_{s_j}(V_j)$ 在一的固定小邻域内。所有结论也可从任意实际层重新启动，$V_0=H$ 只规定了所用细字母读数，不改变实际字母报告核。
