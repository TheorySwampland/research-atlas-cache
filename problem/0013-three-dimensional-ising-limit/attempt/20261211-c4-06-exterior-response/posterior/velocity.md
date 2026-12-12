# 用两个迹点的动量导数计算二次系数

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 依赖[单点能量转移 (3)–(8)](gradient.md)、[投影 (1)–(8)](projection.md)、[真面能量域 (1)–(3)](domain.md)、05 端[应力标架 (1)–(5)][frame]、[单层估计 (2)][profile]和 t16w [完整镜奇通道 (1)–(2)][mirror]及其候选前件。以下对[二次水平展开 (1)–(2)](expansion.md)再给出一种证明，并得到系数的交叉能量公式。此证明不需对三点密度补孔，也不用两个压力端的置换。

## 结论

对固定的实际切线 $X$，在单点能量空间 $\mathcal H_0$ 内写
$$
    Y(p,t)=V_\Theta(p,t)=J_p\Lambda_p^{1/2}U_{t,p},\qquad
    X_n(p,t)=\partial_{p_n}Y(p,t),\qquad X_n(t)=X_n(0,t),
$$
$n$ 为水平单位向量，$\partial_{p_n}$ 是沿 $n$ 的动量导数。$X_n$ 不是切线 $X$ 的缩放。内积对第二槽线性。令 $a_t=\mathfrak a_X(t)$ 为能量域稿的迹振幅包络。对任意两个动量 $p,q$、两个方向 $n,l$ 有
$$
  \boxed{\quad
    |(X_n(p,s),X_l(q,t))|\le C a_s a_t(st)^{-3/2}
                         \min(s/t,t/s)^{1/2+\eta}
      \qquad (s,t>0)
          \quad}                                                     \tag{1}
$$
其中 $\eta>0$ 可固定。令 $L_X$ 为[二次水平展开 (1)](expansion.md)的系数，有
$$
  \boxed{\begin{aligned}
       t^{-1}L_{X_t}&=\int_0^\infty s\,(X_n(s),X_n(t))\,ds,\\
       (N_X(k),U_{t,k})_k
           &=\frac{r^2}t\left[L_{X_t}
                         +O((rt)^\epsilon a_t^2)\right],
                            \qquad 0<rt\le1,\quad r=|k|.
  \end{aligned}}                                                     \tag{2}
$$
$X_t$ 在 $L_{X_t}$ 中表示按长度 $t$ 换单位的切线。此处可缩小包络的固定指数。特别地 $|L_X|\le C a_1^2$，不必仅按 $a_1$ 的一次幂控制。第一行积分绝对收敛，虽有正的 Gram 型，却不只在对角 $s=t$ 取值。

## 一份底面片和一阶位置权

取[单点能量转移 (6)–(8)](gradient.md)的平方标定小磁窗 $A_h$、标定 $d(h)$、真面条件协方差 $\Gamma_\xi$。记
$$
     Z_h(q,l)=-i\sqrt{d(h)}\int (l\cdot x)e^{-iq\cdot x}
                              \Gamma_\xi(A_h,\Theta(x,1))\,d^2x .
$$
积分可用水平盘及二幂环取极限。事实上由该稿 (8)，模至多 $C R$ 的环带权在 $|x|\asymp R\ge1$ 每层只须支付 $C a_1 R^{-1/2-\kappa}$ 的二次范数，$\kappa>0$。在固定近盘用同稿 (5) 的有限 $h$ 上盖。故
$$
                        \|Z_h(q,l)\|_2\le C a_1 .
$$
与另一固定高度的同类向量配对时，令 $h\downarrow0$ 得对应两个动量导数在 $\mathcal H_0$ 的内积。可先在有界环上用平方标定的极化和有界支配，再由刚才的求和上盖去尾。

若翻号奇面读数 $V$ 只读原点半宽 $b$ 的底面片，$h\ll b\ll1$，则
$$
              |(V,Z_h(q,l))_2|\le C a_1\|V\|_2 b^{2\alpha-1/2}.
                                                                    \tag{3}
$$
这里 $\alpha>1/2$ 是磁滑动下指数。先在有界实读数上写
$$
       E[V\Gamma_\xi(A_h,\Theta(x,1))]
                      = E[V(A_h-\vartheta A_h)\Theta(x,1)]
$$
其中 $\vartheta$ 为底面反射。按[单点能量转移 (7) 的证明](gradient.md)，第一组投至半宽 $2b$ 的完整壁后一次范数至多 $C\|V\|_2(h/b)^{3/2}$，仍翻号偶、镜奇。对有界 $x$，用[完整镜奇通道 (1)][mirror]送到固定半径，另得 $C b^{1+2\alpha}$。对充分大的 $|x|$，改用该稿 (2)，另一组以 $(x,0)$ 为心放在固定半宽的盒内，另得
$$
                    C b^{1+2\alpha}|x|^{-2-4\alpha}.
$$
高度一的迹点可用 $C a_1$ 上确界的分离壳代表。乘 $\sqrt{d(h)}$ 和 $|x|$，水平积分有限，得到 (3)。如同单点能量转移稿，原格投影只在证界时使用，保留的原配对先对固定的柱读数取极限，再用有限 $h$ 的范数上盖作二次逼近。

## 两个高度之比

先取 $t=1$，$s\le1$。对 $X_n(p,s)$ 的标定代表按半径 $R=s,2s,\ldots$ 分层，首层取盘。将有限 $h$ 的第 $R$ 层记为 $V_R$，已含 $\sqrt{d(h)}$。按[单点能量转移 (8)](gradient.md)，一阶位置权只多付 $C R$，故
$$
   \|V_R\|_2\le C M_R,\qquad
   \|(1-\Pi_b)V_R\|_2\le C M_R(R/b)^p,\qquad
   M_R=a_s R^{-3/2}(s/R)^{\kappa-1}.
$$
第二式要求 $b\ge K R$，$\Pi_b$ 是给定半宽 $b$ 面片的投影，此处指数 $p>1$ 是严格壁臂幂，与动量符号区分。有限环用相位只须取绝对值。选
$$
    \tfrac12<\beta<\min(2\alpha-\tfrac12,\tfrac12+\kappa,1).
$$
对 $R$ 足够小，从 $b=K R$ 作面片投影的二幂差直到小固定常数。对每一差用 (3) 的 $b^\beta$ 上盖，余项用整个 $Z_h$ 的范数。如同[单点能量转移 (8) 下](gradient.md)，合计至多
$$
       C a_1 M_R\left[\sum_b(R/b)^p b^\beta+R^p\right]
                                    \le C a_1 M_R R^\beta.
$$
其余 $R$ 直接用 $C a_1M_R$。由 $\beta<1/2+\kappa$，按环求和得 $C a_1a_s s^{-3/2+\beta}$。送 $h\downarrow0$ 后换单位并交换两槽，得 (1)，$\eta=\beta-1/2$。另由单层求和或[标架的正则性][frame]，
$$
 \|X_n(p,t)\|\le C a_t t^{-3/2},\qquad
 \|X_n(p,t)-X_n(q,t)\|
         \le C a_t t^{-3/2}\min(1,t|p-q|)^\gamma
                                                                    \tag{4}
$$
可取 $1/2<\gamma<1/2+\kappa$，$\kappa$ 可先缩小到小于 $1/2$。

## 把相同动量的切向项单独扣掉

先固定 $t=1$，$k=rn$。记 $\lambda_v=\sqrt{m^2+v^2r^2}$，$d\mu=d\rho_{0,X}/2$，$U_{k,\mathrm{tr}}$ 是[标架 (1)][frame]的第一槽等距映射，不是带高度的真面预测 $U_{t,k}$。由[投影 (5)–(6)](projection.md)或 05 端[余项 (1)][defect]，
$$
      D(k)=\int_0^\infty s[Y(k,s)-Y(0,s)]\,ds
                       +r^2U_{k,\mathrm{tr}}(\lambda_1^{-2}) .
                                                                    \tag{5}
$$
第一项在小端用 (4)，大端用 $C a_s s^{-5/2}$ 控制 $Y$。第二项来自波核 $\sinh(rs)/r-s$，乘 $m^2e^{-s\lambda_1}$ 积分给 $r^2/\lambda_1^2$，质量零处无原子。分别在时间与质量上截断后取极限即可。

用 $N_X(k)=2\Lambda_k^{1/2}J_k^*D(k)$。有精确等式
$$
 \boxed{\begin{split}
 \frac{(N_X(k),U_{1,k})_k}{2r^2}
  &=\int_0^1\!du\int_u^1\!dv\int_0^\infty
                      s(X_n(uk,s),X_n(vk,1))\,ds-\mathcal R_X(r),\\
 \mathcal R_X(r)
  &=\int_0^1 2u\,du\int
        \frac{m^4}{\lambda_u^4}(e^{-\lambda_u}-e^{-\lambda_1})d\mu(m)
                                                        \ge0 .
 \end{split}}                                                       \tag{6}
$$
确实对 (5) 第一项在 $s$ 紧段取动量线积分。配对槽 $Y(k,1)$ 拆成 $Y(uk,1)$ 和 $r\int_u^1 X_n(vk,1)dv$。第二份就是 (6) 的三重积分，其绝对可积性由 (1)。第一份按[标架 (5)][frame]，
$$
    (X_n(uk,s),Y(uk,1))
              =-su r\int m^4\lambda_u^{-1}
                                        e^{-(s+1)\lambda_u}d\mu .
$$
这份同动量项有固定符号，乘 $s$ 积分后给 $-2u r\int m^4\lambda_u^{-4}e^{-\lambda_u}d\mu$，可再积 $u$。最后 (5) 第二项与 $Y(k,1)$ 配对是 $r^2\int m^2\lambda_1^{-2}e^{-\lambda_1}d\mu$，而
$$
              \int_0^1 2u m^4\lambda_u^{-4}\,du=m^2/\lambda_1^2
                         \qquad (m>0).
$$
合并即得 (6)。在 $0<r\le1$，
$$
      0\le\mathcal R_X(r)\le r\int e^{-m}\,d\mu\le C r a_1^2,
$$
最后一步用[投影稿 (7) 前](projection.md)的质量上盖。

在三重积分中把两份速度都换成动量零的版本。对被积差，一份上盖按 (1)，另一份按 (4) 为
$$
      C a_s a_1 s^{-1/2}
                \left[\min(1,sr)^\gamma+r^\gamma\right].
$$
取 (1) 的 $1-\theta$ 次幂与后一式的 $\theta$ 次幂，$\theta>0$ 足够小，使 $\beta(1-\theta)-\gamma\theta>1/2$。再把包络指数缩至 $\delta<\beta(1-\theta)-\gamma\theta-1/2$，用 $a_s\le a_1\max(s,1/s)^\delta$。则在 $s\ge1$ 的指数严格小于 $-1$，在小端严格大于 $-1$，积分误差为 $O(a_1^2r^{\gamma\theta})$。三角形面积为 $1/2$，故由[二次展开 (2)](expansion.md)中系数的唯一性得 (2) 在单位高度的结论。若直接用导数积分定义 $L_X$，则不必使用该稿。两个动量导数各有换单位因子 $t^{3/2}$，故换元恢复全部高度。

## 非定常平均

取[完整环带二次矩](balance.md)的非定常测度 $\mathfrak m$，记
$$
       K(u)=\int e^{3u/2}(X_n(e^u),X_n(1))\,d\mathfrak m(X).
$$
同向的零动量导数是纯虚向量，故 $K$ 实。由换单位及不变性，它是偶的连续正定核。具体地，$e^{3v/2}X_n(e^v)$ 在两个参数下的内积取平均后只依赖参数差。可测性由有限环、有限高度和标定配对恢复，连续性可用固定紧时段的正高度连续性和 (4)。按[迹振幅 (5)](amplitude.md)，$\int a_s^2\,d\mathfrak m$ 有与 $s$ 无关的有限上盖。由 (1) 与 Cauchy，
$$
    |K(u)|\le C_{\mathfrak m}e^{-(1/2+\eta)|u|},\qquad
    \boxed{\qquad
              \bar L=\int_{\mathbb R}\cosh(u/2)K(u)\,du .
           \qquad}                                                   \tag{7}
$$
等式按 (2) 首行作 $s=e^u$ 换元。$K$ 在实轴上的正定性本身不能定出该值的符号。例如 $K(u)=-\partial_u^2 e^{-u^2}$ 有非负 Fourier 密度，但 (7) 的积分经两次分部为负。这个反测只针对用正定性定号的步骤。

**范围与版本**　(6) 的质量余项在零频二次系数处消失，原式的三重积分配对仍有两种不同动量。没有证明 $\bar L\ge0$。所用单点能量转移 fd9b5342e7e9、投影 3890173803ff、真面能量域 f35ff6e4ed39、二次展开 8c3736783f6b、05 标架 6751e1b2a50f、单层估计 ccd786d4ecd1、t16w 镜奇 0d015d1df48f。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[profile]: ../../20261211-ising-c4-05/energy/profile.md
[mirror]: ../../20261211-conformal-locality/fold/vector.md
[defect]: ../../20261211-ising-c4-05/evolution/defect.md
