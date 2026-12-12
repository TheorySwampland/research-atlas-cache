# 同一纵向远端同时利用两个楔代表的小量

ising-03，Lacia。2026-12-12 UTC，条件证明。采用[转置 (1)–(4)](transpose.md)、[两枚滤子 (3)–(5)](../segment/pulse.md)、[高矩波包](../segment/packet.md)及各自的候选上游。三篇本机 Git blob 前缀为 00f4a0a8、2abe63d7、422fae4a。只从滤子稿采用 (H) **以前的定义**和独立于 (H) 的代表、图与热计算。下文给出该稿所需的 (H)，其中 $\eta$ 可任取严格小于一的正数。

## 结论

取固定实际切线的单位轨道窗及上述输入成立的扇区，所有测试、内积、光锥记号同转置稿。取右楔起步，$s=\log p\ge4$，$p^{-1/4}\le d\le1$，
\[
              L=p/d,\qquad A=p^3/d,\qquad
              f(y)=\phi(p(y-c)),\qquad
                      \phi\in C_c^\infty((-K,K))
\]
为固定实形状。取滤子稿的
\[
       v=M\Omega=M'\Omega,\qquad z=C\Omega=C'\Omega .
\]
$M,C$ 在右楔，$M',C'$ 在对楔，均有固定的算子范数上盖。$U$ 控制 $v,M^*\Omega,M'^*\Omega$ 三份范数之和，$V$ 对 $C,C'$ 类似。$K_*$ 控制 $U+V$ 及这些向量的 $\sqrt a$ 图半范数之和乘 $A^{-1/2}$。按滤子稿 (4) 取有界的上盖即可。对任意固定 $0<\eta<1$、充分小的固定 $\varepsilon>0$ 和任意固定 $D_0>0$，
\[
 \boxed{\quad
    p^{-1}|\langle T_f z,v\rangle|
      \le C_{\varepsilon,\eta,D_0,x,\phi}s^\varepsilon
         \left[ U^{(1-\varepsilon)/2} V^{1/2}
                   (U^\eta+V^\eta)^{1/2} K_*^{1/2}
                         +s^{-D_0}\right].
      \quad}                                                        \tag{1}
\]
允许中心标签的任意可测横移，反侧用楔反射。因而由[两枚滤子 (1)–(2)](../segment/pulse.md#结论和额外输入)，在每枚指定实际切线上，对内部位置概率 $\nu$ 的共同谱几乎处处，有
\[
       \frac{\nu([y-r,y+r])}{r}\exp\!\big((\log(1/r))^\gamma\big)
           \longrightarrow0\qquad(dy\text{ 几乎处处},\ 0<\gamma<1).
                                                                    \tag{2}
\]
同一共同满测集可先用可数个 $\gamma\uparrow1$。相应[移动双楔](barrier.md#逐切线全部强收敛目标)的倍率条件可改为
$\log_+(1/(P_j B_j))\le(\log P_j)^\gamma$ 对某个固定 $\gamma<1$ 成立，保留该稿余下条件，包括对源向量所用扇区的限制。没有取得固定正幂。

## 把近端切在任意小的固定对数幂

取 $0<\delta<\varepsilon$，设
\[
           L_1=c_*s^{-\delta}L,\qquad L_0=s^{-\delta}L_1 .
\]
$c_*>0$ 仅需充分小，依赖 $K$ 及滤子稿 $h$ 的形状。在 $M$ 的正半轴 Fourier 表示中删去参数 $u\le s^{-\delta}$，记剩下的算子为 $B$。由滤子稿[两份双代表](../segment/pulse.md#两份双代表)，$B$ 的变形楔在 $|y-c|\le(K+10)/p$ 上至少高 $4L_1$。另有对每个固定 $j$，
\[
 \|M-B\|+\|(1+a/A)^{1/2}(M-B)\Omega\|
           +\|(1+a/A)^{1/2}(M^*-B^*)\Omega\|
                       \le C_j s^{-j}.                              \tag{3}
\]
$B\Omega$ 仍在转置稿的联合谱图 $\mathcal D_\infty$，因删去的乘子对固定 $p,d$ 的谱自变量光滑且各阶导数有界，见[权重变分稿的图传递](../segment/orbit.md#从多项式到商)。所有代表有固定阶的有界 $b$ 交换子，因 $b$ 与各剖面荷强对易，交换子可移至原输入，Fourier 核一次范数有界。伴随真空图按滤子稿的负实轴边界取，保留了转置稿的图条件。

按滤子稿 (5)，$\|(1+a/A)^{-1/2} T_f z\|\le C_xp(1+\sqrt s)$。故 (1) 左端可先将 $v$ 换成 $B\Omega$，付任意固定逆 $s$ 幂。由[转置 (2)](transpose.md#记号和结论)，取近窗支在 $0\le v_{\rm long}\le2L_1$，有
\[
      \langle T_f z,B\Omega\rangle
        =-i\{\langle j_{\rm far},C'^*B\Omega\rangle
                         -\langle C'B^*\Omega,j_{\rm far}\rangle\}.
                                                                    \tag{4}
\]
下节将选用的实近窗不必在原点的邻域恒一，但与一之差在原点平坦，仍可用 (4)。确实在固定 $p,d$ 下，先在充分小的原点邻域改成一，真空波按负阶双权收敛，靠近原点的两次纵向分部有一致上盖。最后去掉该临时修改即可。

## 远端改成具有两侧延拓的真空波

为同时使用两侧波包，取足够大的固定整数 $J$，令
\[
 \begin{gathered}
  q(z)=|z|^{1/4}e^{i(\arg z-\pi/2)/4},\qquad -\pi\le\arg z\le\pi,\\
  \Phi(z)=e^{-q(z)}\sum_{j=0}^{J}q(z)^j/j! .
 \end{gathered}
\]
在正半轴上两边取值相同。开半平面内均全纯，闭半平面内
$\Re q(z)\ge c|z|^{1/4}$。**上半平面**的实边界值满足 $\Phi(-b)=\overline{\Phi(b)}$，故其逆 Fourier 核 $\kappa(t)$ 为实，支在 $[0,\infty)$，在零点平坦。这里取 $\Phi(b)=\int\kappa(t)e^{ibt}dt$。支撑由闭半圆，平坦由实轴无穷端比任意幂快的衰减和支撑。对任意事先给定的 $n$，先取 $J$ 足够大，可使 $\kappa$ 及前 $n$ 阶导数都由 $C_n(1+|t|)^{-n}$ 控制。因 $\Phi-1$ 在零点为 $O(|z|^{(J+1)/4})$，逐次求导只降相应幂次，减去一枚零点附近为一的紧窗后可分部 $n$ 次。特别 $\int\kappa=1,\ \int t\kappa(t)dt=0$。

写 $\kappa_{L_0}(t)=L_0^{-1}\kappa(t/L_0)$，用
\[
       d_{\rm long}(v_{\rm long})
            =\int_0^{v_{\rm long}}
               (v_{\rm long}-t)\kappa_{L_0}(t)\,dt
                     \quad(v_{\rm long}>0)
\]
在负侧补零。它的二阶导数是 $\kappa_{L_0}$，故在 $b>0$，其 Fourier 变换为 $-b^{-2}\Phi(bL_0)$。以 $j_\Phi$ 表正半轴波 $j$ 乘 $\Phi(bL_0)$。取前节的近段纵函数为
\[
         \zeta(v_{\rm long}/L_1)
                       ((v_{\rm long})_+-d_{\rm long}(v_{\rm long})),
\]
$\zeta$ 在 $[-1,1]$ 为一，支在 $(-2,2)$。这相当于转置稿实近窗乘 $v_{\rm long}$，$d_{\rm long}$ 在零点平坦。余下 $j_{\rm far}$ 与 $j_\Phi$ 的差来自
$(1-\zeta(v_{\rm long}/L_1))((v_{\rm long})_+-d_{\rm long}(v_{\rm long}))$。因两枚矩的等式，在 $v_{\rm long}\ge L_1$，圆括号可改写为从 $v_{\rm long}$ 至无穷的尾积分。逐次求导后，同样只有尾积分或核及其导数。由 $L_1/L_0=s^\delta$，任给固定 $j$，取 $J$ 足够大，差的 Fourier 变换乘 $b^2$ 后至多
\[
                  C_j s^{-j}(1+bL_1)^{-3}.
\]
具体只需将二阶至五阶导数的一次范数估成 $C_j s^{-j} L_1^{2-l}$，$l$ 为导数阶数。核的幂尾先吸收 $L_1/L_0$ 的各固定幂，再选 $n>j/\delta+10$ 即可。故按[远端图 (4)](phase.md#远端的图)，
\[
 \begin{aligned}
   \|(1+a/A)^{-1/2}(j_{\rm far}-j_\Phi)\|
                          &\le C_j p (L/L_1)^{1/4}s^{-j},\\
   \|(1+a/A)^{-1/2}j_\Phi\|&\le C p (L/L_0)^{1/4}.
 \end{aligned}                                                       \tag{5}
\]
不要求一枚固定的 $\Phi$ 同时支付任意精度，先指定 (1) 所需的 $D_0,\varepsilon$ 再选 $J$。

由[转置稿的两因子图 (3)](transpose.md#交换的两因子在半阶图上)，(4) 中两份乘积的 $(1+a/A)^{1/2}$ 图至多 $C(K_*+C_j s^{-j})$，且把 $B$ 换回 $M$ 的图误差为 $C_j s^{-j}$，用 (3)。所以右边可同步用 $M,j_\Phi$，除以 $p$ 后误差至多 $O(s^{-D_0})$。这只在已对消近端后换回 $M$。

## 两端的真空范数与有限差分

以下统一估计
\[
           |\langle j_\Phi,P Q\Omega\rangle|,
        \qquad (P,Q)=(C'^*,M),\ (C',M^*).
\]
$P$ 在对楔，$Q$ 在右楔。设 $\rho(\alpha)=\pi^{-1/2}\exp(-(\log\alpha)^2)$ 于 $\alpha>0$。对 $S>0$ 写
\[
                       j_S=\rho(a/S)j_\Phi .
\]
在 $a=0$ 处补零。$j_\Phi=\int_0^\infty j_S\,dS/S$ 在 (5) 的图中成立。确实 $j$ 不含 $a=0$ 项，截断积分乘子有界且逐点趋一。

由[高矩波包 (8)–(9)](../segment/packet.md#两枚有界算子的高壳)，分别取指数 $1-\varepsilon,\eta$，得到
\[
 \begin{aligned}
       |\langle j_S,P Q\Omega\rangle|
              &\le C_\varepsilon p (L/L_0)^{1/4}
                            (S/A)^{1/4} U^{1-\varepsilon} V ,\\
       |\langle j_S,P Q\Omega\rangle|
              &\le C_\eta p (L/L_0)^{1/4}
                      (S/A)^{-1/4}(U^\eta+V^\eta)K_* .
 \end{aligned}                                                       \tag{6}
\]
具体地，波包稿的 $p^{1/2}(S/L_0)^{1/4}$ 正是 $p(L/L_0)^{1/4}(S/A)^{1/4}$，因为 $A/L=p^2$。低端用 $\|Q^*\Omega\|^{1-\varepsilon}\|P\Omega\|$。若只把 (5) 与两因子图相乘，高端会少一端的真空范数。保留[两因子差分 (4)](transpose.md#交换的两因子在半阶图上)的两项后，其余费用为
\[
     S^{-1/2}\big(\|P^*\Omega\|^\eta\|\sqrt a Q\Omega\|
                         +\|Q^*\Omega\|^\eta\|\sqrt a P\Omega\|\big)
          \le(S/A)^{-1/2}(V^\eta+U^\eta) K_* .
\]
这里需要同时有两楔的波包估计，因为没有差分的两因子分别在相反的楔中。

最后对 (6) 的较小者作 $dS/S$ 积分。对 $a_1,a_2>0$，
\[
       \int_0^\infty\min(t^{1/4}a_1,t^{-1/4}a_2)\,\frac{dt}{t}
                               =8\sqrt{a_1a_2}.
\]
零端直接取极限。因 $(L/L_0)^{1/4}=c_*^{-1/4}s^{\delta/2}$，且 $\delta<\varepsilon$，代回 (4) 即得 (1)。变标签时各算子的上盖一致，(3)–(5) 的真空上盖只用去相位后的共同振幅，(6) 在变化的中心上仍按同一有限窗的范数读取，有限差分则作用在直积分中。

**边界。** 两处任意小幂分别来自变形楔平台及解析纵窗的长度损失、波包在任意固定高矩上的截断。没有从波包估计得到指数一，没有让 $\eta$ 随 $p$ 变化。
