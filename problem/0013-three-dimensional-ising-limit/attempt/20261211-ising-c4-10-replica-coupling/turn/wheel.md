# 一枚真面的有号频环，先抑制径向带外的代价

ising-max-10，Lacia。接[外球预测 (1)–(10)](outer.md)（17b25fa7）和所列输入。另用 t16v [有号磁窗 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)（Git blob 795ccd8a54ee04470d30665a178c66c34727c38b），t16x [锐时面与实时间局域网](../../20261211-ising-kac-fold/modular/energy.md)（6df29cc1），t13y [单环 (2)–(4)][annulus]（0d5cfc64）。本页在这些候选前提下，把预先给定的 $j$ 也放到磁窗的制备里。以前只在沿圆弧的一个方向作窄频操作，同时保留的径向带太宽。

## 逐阶的改进

题定任一实际磁切线 $X$，$K_X(1)=1$，令 $h=h_X,\ n=1+j$，$\kappa>0$ 为单环稿的壁幂余量。可取
$$
    \delta_+/(3/4+\kappa/2)<\theta<1,\qquad
         s=(3+\theta)/4,\qquad\text{特别可取 }\theta=1/3,\ s=5/6 .
$$
于是外球稿 (1)、(2) 和[全阶稿 (1)](every.md)中的 $7/8$ 可以改成 $s$，相应的 $1/8$ 改成 $1-s$。具体地
$$
 \boxed{\begin{aligned}
       c_j(X)&\ge c_s\sqrt n/h(n^s),\\
    \|\mathcal P X_{R,Y}\|_2
       &\ge c_s\frac{R^{-j-1}h(T)^2}
                            {\sqrt n\, h(\max(T,n^s))},
         \qquad T=\frac n{\sqrt{R^2+n(R^2-1)}} ,\quad R\ge1 .
 \end{aligned}}                                                     \tag{1}
$$
故 $R^2-1\lesssim n^{-2/3}$ 时，全部实际切线的预测量级均已匹配。固定倍率分离时，最优线性预测方差在全部可预测方差中至多占 $C n^{-\delta_-/3}$。本页还有同一读数的外球稿 (2)，取 $N=\sqrt j$，允许 $b_0/N\le r\le N^{-\theta}$，$M=N\sqrt{N/r}$。本页不使用 t13y 贴面段的渐近公式。

## 空间和实时间分别选环

在外球稿单位 $U=X_{1/N}$ 中，置 $d=\sqrt{r/N}$。选实、径向、光滑、紧支于小盘的 $\psi$，其 Fourier 变换非负且原点值为一，可取实径向概率窗的自卷积。定义
$$
   f(y)=Nr\,r^{-2}\psi(y/r)\int_{S^1}e^{iNw\cdot y}\,d\bar w,\qquad
   l(p)=\widehat f(p)=Nr\int_{S^1}\widehat\psi(r(p-Nw))\,d\bar w .
$$
圆上用概率测度。此处 $f$ 是有号实窗，支在半径 $c r$ 盘内。对每个固定 $k$ 有
$$
         |l(p)|+r^{-1}|\nabla l(p)|
                     \le C_k(1+r\,||p|-N|)^{-k},\qquad
                             l(Nv)\ge c_2>0\quad (|v|=1).           \tag{2}
$$
在 $|p|\asymp N$ 处只需圆上距最近点 $O(1/(Nr))$ 的弧及其二幂放大，余处直接快降。下盖用最近小弧。

真面测度在动量 $p$ 处的密度为 $\int (|p|^2+\mu^2)^{-1/2}d\rho_U(\mu)\lesssim h_U(|p|)^2/|p|$，用 $\delta_+<1/2$ 对大质量求和。因此
$$
     \|U_0(f)\|_2^2\le C h_U(N)^2/r,\qquad
       \Pr(|U_0(f)|>b h_U(N)/\sqrt r)\le C e^{-c b^2}.              \tag{3}
$$
第一式对 (2) 的径向带积分即可。第二式用有号次高斯，保留第一式的全方差。若以 $|f|$ 代替 $f$ 再用普通 Wick，此处没有同样的估计。

再取一维偶实光滑概率窗 $\zeta$ 支在 $[-c,c]$，$\widehat\zeta\ge0$。以 $H$ 记正时间生成元，取真空波
$$
    \xi=\int 2\cos(Nt)\zeta(t/r)\,e^{itH}U_0(f)\,\frac{dt}{r}.
$$
这里使用实时间。截断 $U_0(f)$ 的乘法算子后，相应真空波来自半径 $C c r$ 菱形内有界元，因积分是一族酉共轭且权的一次范数至多二。$\xi$ 仍在单磁空间，质量 $\mu$ 的 Fourier 振幅为
$$
     l_\mu(p)=l(p)\big(
          \widehat\zeta(r(E_\mu(p)-N))
                       +\widehat\zeta(r(E_\mu(p)+N))\big),
      \qquad E_\mu(p)=\sqrt{|p|^2+\mu^2} .                           \tag{4}
$$
逆 Fourier 支在 $C c r$ 盘内，由余弦波的有限传播。$\mathcal L\xi$ 为 (4) 在 $\mu=0$ 的逆变换，由平面恢复的唯一性在每个紧动量段核验。下节的尾界保证可用平面恢复。

## 仍用一张方片

取 $F=P_1\xi$。按 (3) 截断乘法到 $C'\sqrt{\log(2L/r)}h_U(N)/\sqrt r$，$C'$ 大固定。未截波和截后波之差至多 $C_A(r/L)^A h_U(N)/\sqrt r$，足以吸收入单环稿 (2) 的上界。在 $L=1,2,4,\ldots$ 作同稿 (3)–(4) 的求和。因此
$$
  \|F-\xi\|+
        \|\lambda_F-\mathcal L\xi\|_{\dot H^{-1/2}}\le C e,\qquad
       \|(1-P_L)(F-\xi)\|\le C e L^{-1}\quad(L\ge1),
$$
其中
$$
 \boxed{\qquad
   e=\sqrt{\log(2/r)}\,\frac{h_U(N)\,r^{3/4+\kappa/2}}
                                   {\sqrt{h_U(1/r)}}
             \lesssim_s N^{-\gamma}
             \quad\text{对某 }\gamma>0 .
       \qquad}                                                      \tag{5}
$$
末步只用 $h_U(N)\lesssim N^{\delta_+},\ h_U(1/r)\gtrsim1$ 和所取 $\theta$。还可保留分母用严格下幂改进门槛。外球稿 (5) 同样成立，以 $e$ 代 $\epsilon$。

## 方向的全圆平均

用外球稿的 $S_v,L_{\mu,v},Q_v$，这次**在整圆上**平均。因为
$\int_{S^1}(1+|p+Nv|)^{-8}d\bar v\le C/N$，外球稿 (7) 变为可以同时取到
$$
 \begin{gathered}
    \int_{\mu\le u} Q_v(\mu)d\rho_U
                  \le C(e^2/N)\min(1,h_U(u)^2)\qquad (u>0),\\
    \|S_v(F-\xi)\|_2\le C e/\sqrt N,\qquad
    |(\lambda_F-\mathcal L\xi)(\widetilde H_v)|\le C e .
 \end{gathered}                                                      \tag{6}
$$
具体用该式证明中的同一非负总和，及单阶稿 (3)–(4) 的 Fourier 平均。没有假定 $F$ 也旋转不变。

对每一方向都有
$$
                    \|S_v\xi\|_2\le C h_U(1/d)/\sqrt N .             \tag{7}
$$
在 $|p+Nv|\le N/2$，有
$$
       1+r|E_\mu(p)-N|+r\,||p|-N|
             \ge c(1+d\mu).
$$
因 $E_\mu-|p|\gtrsim\mu^2/N$ 当 $\mu\le N$，其余时至少 $c\mu$，且 $r\ge d$。所以 (2)、(4) 给任意固定次的 $(1+d\mu)^{-1}$。$S_v$ 乘子在动量上有共同的平方积分界，积分质量后得 (7)。离此区域用 $S_v$ 快降与 (3)。调制号反向时整篇同时取共轭。

## 主项在所有方向保留

用外球稿 (6) 的带截断 $L_{0,v}=\widetilde H_v$。由 (2)、(4) 的 Lipschitz 界及抽去载频后的共同 Fourier 一次矩，
$$
        (\mathcal L\xi)(\widetilde H_v)
                       =l_0(-Nv)\widetilde H_v(0)+O(r).
$$
首因子由 (2) 及 $\widehat\zeta(0)=1$ 有固定正下盖。第二因子实部有正下盖，因为
$$
         e^{-iNv\cdot b}(1-4/N^2+i v\cdot b/N)^j
                   =\exp\big(-4+(v\cdot b)^2/2+O(N^{-1})\big)
$$
在平移窗支撑上一致。故 $\operatorname{Re}\lambda_F(\widetilde H_v)\gtrsim1$ 对 (6) 的方向成立，模也有共同上盖。

同样 $|l_\mu|\le C$，在 $|p|\ge N/2$ 有 $|l_\mu-l_0|\le Cr\mu^2/N$。故外球稿 (8)–(10) 直接使用，(9) 的 $\sqrt{Nr}\epsilon$ 换成 $e$，(10) 的 $D$ 换成一。换回原球，取 $G=S_v F$，有
$$
       |\ell_{Y_+}(G)|\asymp 1/h(N),\qquad
            \|P^{\rm ang}G\|_2\le C h_U(1/d)/N .
$$
第二式用 (6)、(7) 及单阶稿 (8)。由外球稿末节同样的旋转和归一化得到 $\ell_Y(A)\asymp N/h(M)$ 和外球稿 (2)，其中 $M=N/d$。取
$M=\max(N^{(3+\theta)/2}, C_0 T)$ 并按该节用线性窗补上 $M>N^2/\sqrt{b_0}$ 的部分，得 (1)。这里仍未把有效质量降至固定分离倍率的自然尺度 $\sqrt n$。

[annulus]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/annulus.md
