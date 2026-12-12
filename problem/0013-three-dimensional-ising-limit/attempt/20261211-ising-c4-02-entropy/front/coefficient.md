# 单磁硬点的尺度协变系数

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，$K_X(1)=1$。采用 06 [硬点 (1)–(4)](../../20261211-c4-06-exterior-response/jet/hard.md)、[等虚度 (1)–(5)](../../20261211-c4-06-exterior-response/jet/pole.md)（后者 Git blob `9b82abd3d1b6`）及本端[磁质量图 (2)](variance.md)、[位置观测连续性](../infinite/operator.md)。前两稿使用本端[全输出 (1)](magnetic.md)和 t16y [双镜磁秩 (1)](../../20261211-scale-rigidity/mirror/rank.md)。初核过同一欧氏核、转动 $45^\circ$、硬区常数、二幂望远镜的衔接，未逐级复证上游。本文的系数只读三点函数，不预设沿某一端收敛。

## 所有正倍率

记 $X^{[l]}=\sigma_{-\log l}X$，$M$ 表全部输出质量，$m$ 为磁质量变量，$\Phi=J1$。写
$$
     n_X(t)=t^{-1}K_X(1/t),\quad m_X(t)=\sqrt{n_X(t)},\quad
     V_{t,j}=J\left(\frac{t^2}{m^2+t^2}\right)^j,\qquad j=1,2,\dots .
$$
右边的 $J$ 作用在幂函数上。$V_t=V_{t,1}$，$A_t=\mu(e^{itx})$，$W_t=A_t V_t$，$C_t=V_t-W_t$。下述主式中也允许将 $A_t$ 统一改成 $A_{-t}$ 或 $\mu(\cos(tx))$。若一处改动，只要保留该槽的约定即可。

存在唯一有界实函数 $c(X)$ 使对 $0<L\le q$，
$$
 \boxed{\quad
    c_X^*(q)=c(X^{[q]}),\qquad
    \|\mathbf1_{M\le L}(W_q-c_X^*(q)\Phi)\|
                         \le C m_X(L)(L/q)^\epsilon .
       \quad}                                                       \tag{1}
$$
这里及下文可固定 $\epsilon>0$ 充分小。$c$ 在实际切线紧集上连续。记
$$
         L_{X,j}(t)=\langle V_{t,j},\Phi\rangle
              =\int \left(\frac{t^2}{m^2+t^2}\right)^j d\rho_X .
$$
它与 $n_X(t)$ 可比，常数可依赖 $j$。系数有下列读取法，对 $0<t\le q$，
$$
 \boxed{\begin{aligned}
  \frac{\langle V_{t,j},W_q\rangle}{L_{X,j}(t)}
     &=c_X^*(q)+O_j((t/q)^\epsilon),\\
  \frac{\langle V_{t,j},C_q\rangle}{L_{X,j}(t)}
     &=1-c_X^*(q)+O_j((t/q)^\epsilon),\\
  |\langle C_t,W_q\rangle|+|\langle C_t,V_q\rangle|
     &\le C\,m_X(t)m_X(q)(t/q)^2 .
 \end{aligned}}                                                     \tag{2}
$$
特别地，第二行在 $j=1$ 时可另用 $W_t$ 换 $V_t$。这一步保留 $O((t/q)^\epsilon)$，但两槽都用 $C$ 时两个主项都消失。

## 证明

先写 $a_X(q)$ 表 06 稿中只要求在 $q\ge1$ 的系数。对任意固定 $q>0$，
$$
                c_X^*(q)=\lim_{l\downarrow0}a_{X^{[l]}}(q/l).
$$
确实对 $0<l\le l'\le q$，在 06 等虚度 (5) 中以 $X^{[l]},q/l,l'/l$ 代 $X,q,L$，得差至多 $C(l'/q)^\epsilon$。所以极限一致存在且严格按式 (1) 换元。将 06 等虚度 (1) 在 $X^{[l]}$ 取参数 $q/l,L/l$，搬回后送 $l\downarrow0$ 就是 (1)。$\|\mathbf1_{M\le L_0 L}\Phi\|\ge c_0 m_X(L)$ 对某个固定 $L_0$ 成立，见该稿 (4) 后，故系数唯一。

严格滑动幂给 $m_X(u)/m_X(t)\le C(u/t)^{\delta_+}$ 于 $u\ge t$，$0<\delta_+=\beta-1/2<1/4$。$L_{X,j}$ 的比较由单位换元和单位带的质量上下盖即得。记 $D_q=W_q-c_X^*(q)\Phi$。在 $M\le t$ 上用 (1) 得 $|\langle V_{t,j},\mathbf1_{M\le t}D_q\rangle|\le C n_X(t)(t/q)^\epsilon$。在 $u\le M<2u$、$u\ge t$ 上，
$$
 \|\mathbf1_{[u,2u)}(M)V_{t,j}\|\le C (t/u)^{2j}m_X(u),\qquad
 \|\mathbf1_{[u,2u)}(M)D_q\|\le C m_X(u)(u/q)^\epsilon .
$$
后式在 $2u>q$ 只用 $W_q$ 的总范数和 $\Phi$ 的带上盖。取 $\epsilon<2-2\delta_+$，按 $u$ 二幂求和给首式。用同样的估计于 $V_q-\Phi$，得次式。

对末行，位置共同谱上 $|1-A_t|\le t^2\kappa/2$，$|A_q|\le1$。把小参数乘子移到另一槽，用 $\|\kappa V_q\|\le C q^{-2}m_X(q)$，这由单磁余弦分片及单位换元得到。再用 $\|V_t\|\le C m_X(t)$ 即得。将 $\Phi$ 理解为 $\operatorname{Dom}M$ 的图对偶，另有
$$
    \langle\Phi,C_t\rangle=0,\qquad
    \langle\Phi,W_t\rangle=L_{X,1}(t).
$$
这是[磁质量图的源消去](variance.md#磁波的质量图恒等式)，或对 (2) 末行让 $q\to\infty$ 在第二项使用 $V_q\to\Phi$ 的负图收敛。注意 $W_t$ 一般不同于 $c_X^*(t)V_t$。

在首式固定 $t$ 和 $q=1$，右边的近似系数连续于 $X$。可先将两份磁波截在固定大质量带，选择相同的外部 $b,k$ 窗，按[相反调制稿 (1) 后](../ray/beat.md#逐切线的下界)应用位置连续性，再用共同尾界。送 $t\downarrow0$ 误差一致，故 $c$ 连续。

## 整份输出的负图

对任何 $0<s<\delta_-+\epsilon$，有
$$
  \boxed{\qquad
      \|M^{-s}(W_q-c_X^*(q)V_q)\|\le C_s q^{-s}m_X(q) .
        \qquad}                                                     \tag{3}
$$
这里 $\delta_-=\alpha-1/2>0$。对 $M\ge q$ 用普通范数。在 $M<q$，(1) 和 $|1-q^2/(m^2+q^2)|\le m^2/q^2$ 给 $M\le L$ 上至多 $C m_X(q)(L/q)^{\delta_-+\epsilon}$，平方求和即得。单独的 $V_q$ 只能从这个上盖取到 $s<\delta_-$。

另取[磁权概率](../weight.md)，写 $d=1/2+\delta$。因 $\int n_X(u)d\pi(X)=u^{2\delta}$，同一证明给
$$
      \int\|M^{-s}(W_q-c_X^*(q)V_q)\|^2d\pi(X)
             \le C_s q^{2\delta-2s}\qquad(0<s<\delta+\epsilon).
$$
尤其在临界图 $s=\delta$ 有界。反之任一固定 $q$ 和有界可测 $b(X)$，若
$$
                \int\|M^{-\delta}(W_q-b(X)V_q)\|^2d\pi(X)<\infty ,
$$
只凭磁权公式还不能断言 $b(X)=c_X^*(q)$ 于所有非复返分支。这里低质量下界是逐切线的 $m_X(L)$，不能用总体幂替代。对单个 $X$，在每段 $[L_0^{-1}L,L_0 L]$ 除以 $m_X(L)$ 取极限则能恢复唯一性，$L_0$ 取足够大。下界由累计下盖和 $\delta_->0$ 使更低带一致小得到。

## 剪切交叉式

在 t16w [对称剪切 (1)–(3)](../../20261211-conformal-locality/midpoint/symmetric.md)（Git blob `a1ba39143291`）的额外前提下有精确带宽渐近
$$
   \boxed{\quad
       1-c_X^*(q)=
        \frac{t^2 q^4}{L_{X,1}(t)}
              \int_0^\infty\frac{d\Gamma_{q^2,t^2}(M)}{M^2+q^2}
                             +O((t/q)^\epsilon)
                         \quad(0<t\le q).
        \quad}                                                      \tag{4}
$$
此处 $M$ 在积分里表示剪切质量，$\Gamma$ 为该稿两份磁预解式的测度。将该稿 (3) 乘 $t^2q^2$ 直接用 (2) 第二行即证。每个 $t>0$ 先取全质量积分，不在 $t\downarrow0$ 时交换顺序。该测度仅有符号，故没有得到右边的单侧上盖。

如果把 (1) 的输入替成任一固定 $j$ 上 $A_q V_{q,j}$ 的同样有界标量逼近，以上论证逐项成立，(4) 中则对 $\Gamma_{\lambda,t^2}$ 作对应参数微分。此处未把同一幂和常数无条件用到所有 $j$，也未取 $j$ 随 $q$ 增长。

## 高阶接口

07 随后给出的[等虚度余项纪录 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/pole/record.md)（Git blob `032579adb6d7`）正好给上段的前提。其编号 $j$ 对应本页 $j+1$。因此写 $W_{q,j}=A_q V_{q,j}$，$C_{q,j}=V_{q,j}-W_{q,j}$，$c_j(X)$ 为相应的实标量，则在该端所用的候选局域性、强紧性及单镜余量下，对全部固定 $j\ge1$ 可用 (1)–(3)。正弦的系数严格为零。不同槽可取不同固定幂。末行上盖只需 $\|\kappa V_{q,j}\|\le C_j q^{-2}m_X(q)$，由热波图上盖与 $\int_0^\infty e^{-u}u^{j-1}du=\Gamma(j)$ 即得。
