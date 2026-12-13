# 每个角阶的磁矩下界，分母到四分之三次幂再除根号对数

ising-max-10，Lacia。接[后方半盒 (1)–(4)](past.md)（44e9a0d4）、[短时间余弦窗 (1)–(4)](cosine.md)（f44c31d3）、[能带等距 (1)](isometry.md)（6b7f8eaf）、[中间段 (1)](medium.md)（ba836a5b）、[同时预测 (1)–(10)](outer.md)（17b25fa7）、[选向 (8)](focus.md)（31d386cc）和其中候选输入。另用 02 [全物理低质量 (1)](../../20261211-ising-c4-02-entropy/beam/global.md)、[自由波 (1)](../../20261211-ising-c4-02-entropy/beam/cauchy.md)（Git blob d9c7f350、d34e9a14）。以下不要求反演或尺度协变。

## 全距和全阶

题定任一实际磁切线 $X$，$K_X(1)=1$，$h=h_X$。写
$$
      n=j+1,\qquad M_0=n^{3/4}/\sqrt{\log(2+n)},\qquad
             T=\frac n{\sqrt{R^2+n(R^2-1)}} .
$$
面积球谐规范下的远磁矩及真实外球预测有
$$
 \boxed{\begin{aligned}
        c_j(X)&\ge c\frac{\sqrt n}{h(M_0)},\\
      c\frac{R^{-j-1} h(T)^2}{\sqrt n\,h(\max(T,M_0))}
        &\le\|\mathcal P X_{R,Y}\|_2
          \le C\frac{R^{-j-1}}{\sqrt n}h(T)
                 \qquad(R\ge1).
 \end{aligned}}                                                     \tag{1}
$$
常数共同，无例外阶。故 $R-1=O(\log n/\sqrt n)$ 已有同阶上下盖。固定分离倍率以上，线性方差比例至多
$C n^{-\delta_-/2}(\log(2+n))^{-\delta_-}$。同样的上盖适用于最优磁矩读数投到所有球内线性磁窗的平方范数。$M_0$ 与固定倍率的自然质量 $\sqrt n$ 仍有幂次差距。

实际再取 $N=\sqrt j$，大 $j$ 及
$$
       1\le\tau\le c_0\log N,\qquad
       u=\sqrt{N/\tau},\qquad M=Nu
$$
（$c_0>0$ 共同充分小）。对每一 $\tau$ 有同一份实球内读数 $Z$，$\|Z\|_2\le1$，$\ell_Y(Z)\asymp N/h(M)$，满足
$$
  \boxed{\quad
     E[Z X_{R,Y}]=\ell_Y(Z) C_j(1,R)
                \big(1+O(N^{-\gamma}+(T/M)^2)\big),
                    \qquad R^2-1\ge 1/n .
     \quad}                                                        \tag{2}
$$
这里 $C_j(1,R)$ 是两球协方差，$\gamma>0$ 共同。特别同一读数可供所有 $T=o(M_0)$。

## 真空腿的精度

在小片单位 $U=X_{1/N}$ 选足够小的固定半径 $d_0$，让半盒稿 (1) 的 $C_1 d_0<1/2$。取实非负光滑概率窗 $\psi$ 支在半径 $d_0/10$ 的平面盘。令 $b$ 是余弦稿 (3) 的任一固定偶光滑概率窗，取 $\eta=c_1/\tau$，$c_1$ 小固定。用该稿 $h_\eta,m_\lambda$，$\widehat h_\eta=m_\lambda$（正相位）。只用 $m_\lambda(0)=1$、正轴上的共同快降和导数有界。取局域磁场
$$
        A_0=\int h_\eta(s)\,
           \phi_U(\tau s,(\psi(\cdot)e^{-iN(\cdot)_1})
                                       (\cdot+\tau s e_1))\,ds .
$$
它支在 $d_0$ 菱形内，等距稿的纵频为 $\sqrt2 N$。记
$$
     A_*=A_0+\mathsf C A_0^*\mathsf C,\qquad
                   E_\mu=\sqrt{|p|^2+\mu^2}.
$$
原场是实时间涂抹，$\mathsf C$ 是真面复共轭。于是 $A_*\Omega$ 的单磁振幅是
$$
     a_*(\mu,p)=\widehat\psi(p+Ne_1)
       \{m_\lambda(\tau(E_\mu+p_1))+m_\lambda(\tau(-E_\mu+p_1))\}.
                                                                    \tag{3}
$$
这里为保时间反演取两项。第二项在有效带很小；它使右边在能量上为偶，即使测试本身为复。逆 Fourier 有 $d_0$ 盘内支撑，由实时间余弦的有限传播。零质量值给自由波的首项，按 02 全物理低质量的唯一性在各紧动量段验证。

有
$$
       \|A_0\Omega\|\le C h_U(u)/\sqrt N,\qquad
                       \|A_0^*\Omega\|=O(N^{-3}).
$$
前式与局域磁波稿 (3)–(5) 同一谱积分，因正轴有共同快降。后式用降频端转移至少偏离中心 $cN$ 才可能接到真空，涂抹窗去载频后的每个固定阶半范数至多 $C_k e^{C\tau}$。后面的常数 $c_0$ 可同时满足这里的有限阶要求。

等距稿 (1) 取 $s=9/10$，将 $c_0$ 减到足够小得
$$
       \|(|A_0|^2-\|A_0\Omega\|^2)\Omega\|
                         \le C N^{-2/5} h_U(\sqrt N)^2/N .
                                                                    \tag{4}
$$
具体只付有限个固定阶半范数的多项式，故 $N^{-9/20}e^{C'\tau}$ 可用所示幂上盖。在 $A_0$ 的极分解中把模截到 $C h_U(u)/\sqrt N$，$C$ 充分大，得有界局域元 $B$。在真空上该操作的误差至多 (4) 右边除以阈值；伴随真空腿误差至多 $\|A_0^*\Omega\|$。置 $A=B+\mathsf C B^*\mathsf C$，故 $A$ 满足半盒稿 (3)，翻号奇，且
$$
 \begin{aligned}
       \|A\|&\lesssim h_U(u)/\sqrt N,\\
       e:=\|(A-A_*)\Omega\|+\|(A^*-A_*^*)\Omega\|
                             &\lesssim N^{-1/2-\gamma} .
 \end{aligned}                                                       \tag{5}
$$
确实 $h_U(\sqrt N)\lesssim N^{\delta_+/2}$，$h_U(u)\gtrsim1$，故 $\gamma=1/10$ 已足够。真空图上的所有公式可先保持有界截断再撤去。时间反演将两份真空腿相互换回。

## 后方半盒的磁矩

按半盒稿取 $Z^-_A$，放在原球的面片 $(t,y/N)$ 及其过去，
$t=1-4/N^2$。固定 $d_0$ 的选择使整个半盒严格在开球内。用
$$
              H(y)=(t+i y_1/N)^j,\qquad c_*=\frac{2^{-j/2}}{a_j}.
$$
由半盒稿 (4)、(5) 的两腿误差及 02 自由波数据，
$$
   \frac{g_X(1/N)}{c_*}\ell_{Y_+}(Z^-_A)
       =\int e^{-iNy_1}\psi(y) H(y)\,d^2y+O(N^{-\gamma}).
                                                                    \tag{6}
$$
说明测试。固定支撑截断后，$H$ 是 $e^{iNy_1}$ 乘一致光滑幅，$\dot H^{1/2}$ 代价至多 $C\sqrt N$，故两腿误差付 $C\sqrt N e$。在 (3) 置 $\mu=0$，$|p+Ne_1|\le N/2$ 时第一个乘子与一之差至多 $C\tau |p_2|^2/N$，第二个由余弦稿 (4) 有 $C_k e^{C\tau} N^{-k}$ 界。补集用 $\widehat\psi$ 的快降吸收 $e^{C\tau}$。积分误差均能吸入 (6)。主项趋于 $\int\psi(y)e^{-4+y_1^2/2}d^2y>0$。

## 真实外球

将半盒稿 (3) 后的逐质量公式用于 $Z^-_A$，以 $m=N\mu$ 记原磁质量，置
$$
    \mathcal H_\mu(y)=H(y)
       \frac{I_j(m\sqrt{t^2+|y|^2/N^2})}{I_j(m)},\qquad
               W_R(\mu)=I_j(m)V_j(Rm),\qquad v=T/N .
$$
测试在 $d_0$ 盘邻域乘固定截断，保持 $t^2+|y|^2/N^2<1$。此时
$$
   \frac{g_X(1/N)}{c_*}
       \frac{E[Z^-_A X_{R,Y_+}]}{C_j(1,R)}
      =\frac{\int W_R(\mu) u^A_\mu(\mathcal H_\mu)\,d\rho_U(\mu)}
                     {\int W_R(\mu)\,d\rho_U(\mu)} ,
                                                                    \tag{7}
$$
$u^A_\mu$ 是 $A\Omega$ 的单磁截面逆 Fourier。由外球预测稿 (3)、(6)、(8)，
$$
       W_R(\mu)\lesssim e^{-c\mu/v},\quad
       \int W_R\,d\rho_U\asymp h_U(v)^2,\quad
       |\widehat{\mathcal H}_\mu(p)|
                \le C_k(1+\mu/N)^{2k}(1+|p-Ne_1|)^{-k}.
$$
$R^2-1\ge1/n$，故 $v\lesssim N$。

把 $u^A_\mu$ 换成 (3) 的逆变换，(7) 的比值只付 $O(\sqrt N e)$。事实上对 $A-A_*$，两腿在半径固定的菱形，由 02 全物理低质量 (1) 及自由波 (1)，其单磁投影 $\mu\le w$ 的二次范数至多
$C e\min(1,h_U(w))$，$w\le1$ 用两式合并，$w\ge1$ 直接收缩。每份测试带能量权的二次范数至多 $C\sqrt N(1+\mu/N)^{C'}$。按 $\mu/v$ 分段作谱 Cauchy 即得。这一步保留了 $v\downarrow0$ 的精度。

再将 (3) 的两个乘子之和换成一。按 (6) 的同一分段，$|p+Ne_1|\le N/2$ 时第一个误差至多 $C\tau(|p_2|^2+\mu^2)/N$，第二个继续快降。将 $\mathcal H_\mu$ 换为 $H$ 另付 $C(\mu/N)^2$，用逐质量稿 (5) 及半径平方之差 $O(1/N^2)$。故在 (7) 中总误差至多
$$
          C(N^{-\gamma}+\tau v^2/N)=C(N^{-\gamma}+(T/M)^2).
$$
保留的主项与 (6) 相同。这没有要求逐质量误差在 $m$ 趋零时逐点收敛。

## 归一

$\|Z^-_A\|_2\lesssim h_U(u)/\sqrt N$。取与 (6) 匹配的单轴角频投影，选向稿 (8) 用于半径 $C/N$ 的整个半盒，故范数至多 $C h_U(u)/N$。两份配对都保留，按外球预测稿末节转至指定的实 $Y$。由于 $c_*/g_X(1/N)\asymp1/h_X(N)$，取实主项放大得 (2)。$\tau=c_0\log N$ 直接给 (1) 首行。

当 $T\le N^{3/2}/C'$，可取 $M=\max(N^{3/2}/\sqrt{c_0\log N},C'T)$，$C'$ 充分大，应用 (2) 及两球协方差估计。余下 $T\gtrsim N^{3/2}$ 时若 $j(R-1)$ 有界，用线性窗下盖已同阶。若它趋于无穷，$\sqrt j(R-1)$ 有界，由中间段稿 (1) 同样给出下盖。任意列取子列分出两种情形给统一常数。有界小阶用线性窗。上盖由移动峰稿，方差比例由外球预测稿的线性标定。
