# 平面高切向动量下的局域磁波

ising-max-10，Lacia。沿用[交替积及局域截断 (1)–(3)](jump.md)（5ebab29d）、[能带等距 (1)–(2)](isometry.md)（6b7f8eaf）、t13y [单环 (2)][annulus]（research-task Git blob 0d5cfc64）及其候选输入。用 t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)（5064b929）及滑动幂。题定模型的任意实际磁切线 $U$，$K_U(1)=1$。允许随指标换切线。

## 可局域的波

取 $N\to\infty$ 及质量尺度 $u$，满足
$$
                u/N\to0,\qquad
              \tau=N/u^2\le C,\qquad L=N\tau\to\infty.
$$
$\tau$ 是实时间窗的长度单位。取 $\psi$ 为支在开方片 $Q$ 内的固定光滑紧支函数。$Q$ 与 $\psi$ 在本页固定，允许任意小。物理单磁空间中定义
$$
          \widehat \Xi(\mu,p)
              =\widehat\psi(p+Ne_1)\,w(\mu/u),\qquad
          w(\nu)=e^{-\nu^2/4},\qquad
          D=\int w(\mu/u)^2\,d\rho_U(\mu)\asymp h_U(u)^2 .
$$
空间 Fourier 用 $e^{-ip\cdot y}$。若 $P_Q$ 表条件到这张真面方片，则
$$
 \boxed{\quad
   \|(1-P_Q)\Xi\|=o(\sqrt{D/N}),\qquad
     \|\Xi\|^2=\frac D N\left(\int|\widehat\psi(p)|^2\,d^2p+o(1)\right).
        \quad}                                                     \tag{1}
$$
所以一枚带有非平凡质量滤波的物理磁波可由欧氏真面上的**非线性读数**在自身二次尺度逼近。$P_Q$ 只要求读磁迹生成的资料。第二式直接用谱测度 $d^2p\,d\rho_U(\mu)/\sqrt{|p|^2+\mu^2}$，在 $|p+Ne_1|\le N/2$ 支配收敛，补集用快降和 $1/|p|$ 的局部可积性。$D$ 的比较由滑动幂和正质量累计。

## 沿一条光线平移

固定 $0<\eta<1$，可取 $h_0\in C_c^\infty((-\eta,\eta);\mathbb C)$，使
$$
  \left|\int h_0(s)e^{is z}ds-e^{-z/2}\right|
                          \le \epsilon(1+z)^{-4}\qquad (z\ge0).      \tag{2}
$$
这里 $\epsilon>0$ 可任意小，$\eta,\epsilon$ 的依赖不要求有量化上界。证明是在半轴连续且乘 $(1+z)^4$ 后趋零的函数空间上用对偶。若这些变换的线性张成不稠密，则有非零的 $(1+z)^4$ 乘有限复测度在半轴上，其 Fourier 变换在 $(-\eta,\eta)$ 分布意义下为零。先以充分小支撑的光滑近似单位在变换侧卷积，原测度因多出快降已为有限测度，变换在稍小开段为零。它是上半平面有界全纯函数的连续边值，跨零段反射即得恒零。撤卷积矛盾。

置 $m_0(z)=\int h_0(s)e^{isz}ds$。对任意空间窗 $f$ 作实时间涂抹
$$
       A(f)=\int h_0(s)\,
          \phi_U\big(\tau s,\ (f(\cdot)e^{-iN(\cdot)_1})
                                  (\cdot+\tau s e_1)\big)\,ds .
$$
即将调制后的整枚真面窗向 $-e_1$ 平移 $\tau s$，同时沿实时间前进 $\tau s$。真空腿在单磁列的振幅为
$$
       \widehat{A(f)\Omega}(\mu,p)
            =\widehat f(p+Ne_1)
                  m_0\left(\tau(\sqrt{|p|^2+\mu^2}+p_1)\right).      \tag{3}
$$
复窗使时间导数一侧可选。对 $f=\psi$，
$$
            \limsup\frac{\|A(\psi)\Omega-\Xi\|}{\sqrt{D/N}}
                         \le C_\psi \epsilon .                     \tag{4}
$$
确实在 $p+Ne_1$ 和 $\nu=\mu/u$ 的紧集上，
$$
    \tau(\sqrt{|p|^2+\mu^2}+p_1)
            =\frac{\tau(p_2^2+\mu^2)}{\sqrt{|p|^2+\mu^2}-p_1}
                     =\nu^2/2+o(1).
$$
$|p+Ne_1|\le N/2$ 时该量至少为 $c\min(\nu^2,\sqrt L\,\nu)$。在其余部分可先按每个 $p$ 积质量。至 $4(|p|+N)$ 为止用 $1/|p|$ 及滑动幂，以上按 $m_0$ 在正轴的快降。因 $\tau^{-1}\le N$ 终究成立，至多付 $N,|p|$ 的固定幂和局部可积的 $1/|p|$，由空间 Fourier 尾吸收。故对每次固定的 $h_0$ 可截紧，最后对 (2) 的误差按归一质量 $d\rho_U(u\nu)/D$ 的共同幂上盖积分。这样 (4) 常数不依赖 $\eta$。

## 在每一小块内制备

取 $l=\eta\tau$，用半宽 $C_1 l$ 的光滑单位分解写 $\psi=\sum_i f_i$，块数 $\le C_\psi l^{-2}$，在中心 $y_i$ 以 $l$ 为单位时窗 $f_i(y_i+l\,\cdot)$ 的所有固定阶导数有共同上盖。$\eta$ 足够小使这些块到 $Q^c$ 保持共同正距。$A(f_i)$ 定位在中心 $y_i$、半径 $C_2 l$ 的开菱形内。对固定 $\eta,h_0$，一致于各块有
$$
  \limsup\ \sup_i\frac{\|A(f_i)\Omega\|}{l\sqrt{D/N}}\le C_\psi .
                                                                    \tag{5}
$$
这里及下文取 $\epsilon\le1$。确实在 (3) 中用 $q=l(p+Ne_1)$，提出 $l^2$ 的 Fourier 幅因子。$Nl=\eta L\to\infty$ 且 $ul=\eta\sqrt L\to\infty$，在 $q,\nu$ 的紧集上仍有 (4) 所用的近似。小动量奇性处以 $p/N$ 换元，$N/|p|=|q/(Nl)-e_1|^{-1}$，积分至多付 $Nl$ 的多项式。质量积分至 $4(|p|+N)$ 对 $D$ 的比也只付 $\sqrt L(1+|q|/(Nl))$ 的固定幂，尾部同 (4)。故固定 $\eta,h_0$ 后补集可忽略。主段上 (2) 给共同上盖，得到 (5) 中**不依赖 $\eta,h_0$** 的常数。

在 $l$ 的单位下，除去常相位后，$A(f_i)$ 是 $l^2 g_U(l)$ 乘交替积稿的移频元。确实 (3) 前的时空测试包含因子 $e^{-iN(y_1+t)}$，纵频可取 $\sqrt2 Nl$；其余模板对固定 $\eta,h_0$ 属于有界光滑族。该稿的真空单位换回后是
$$
       l^2 g_U(l)(\sqrt2 Nl)^{-1/2}
                        h_{U_l}((\sqrt2 Nl)^{1/2})
                       \asymp_{\eta} l\sqrt{D/N}.
                                                                    \tag{6}
$$
设 $\zeta_i=A(f_i)\Omega$。取 $p>1$ 为单环 (2) 放松后的幂，例如 $1<p<5/4+\kappa/2$。对任意在上述小菱形中有界的 $B_i$，在 $Q$ 内用半边长固定的同心于小块的方片，得到
$$
            \|(1-P_Q)\zeta_i\|
               \le C_{\psi,Q} l^p\|B_i\|
                                  +\|\zeta_i-B_i\Omega\| .          \tag{7}
$$
这里采用单环稿的真实面二次估计，或只用其中逐图样的严格自由壁幂 $1+\kappa$。

## 两种长度次序

只需分别考虑 $\tau\to0$ 或 $\tau$ 有固定正下盖的子列。

* $\tau\to0$。固定一次足够小的 $\eta$ 和满足 (2) 的 $h_0$。在交替积稿 (2) 取截断因子 $l^{-\lambda}$，$0<\lambda<p-1$，再取充分高的固定阶。由 (6)–(7)，每块代价至多 $C_{\eta,h_0} l^{p-\lambda} l\sqrt{D/N}$。全部小块相加后在所需单位中为 $o(1)$。最后送 $\epsilon\downarrow0$。
* $\inf\tau>0$。每个固定 $\eta$ 只需有限个块。可在 (7) 中取
  $\|B_i\|\le C_\psi' l\sqrt{D/N}$，
  $\|\zeta_i-B_i\Omega\|=o_{\eta,h_0}(l\sqrt{D/N})$。由能带等距稿 (1) 以及 (5)–(6)，
  $$
      \|(|A(f_i)|^2-\|\zeta_i\|^2)\Omega\|
                          =o_{\eta,h_0}(l^2 D/N).
  $$
  把极分解的模截到 $C_\psi' l\sqrt{D/N}$ 即可，常数取 (5) 上盖的两倍。谱上用 $(x-b)_+\le |x^2-a^2|/b$ 于 $0\le a\le b$。这也适用于可能很小的真空腿，不需除以其范数。令 $N$ 先趋无穷，(7) 全部相加后代价至多 $C_{\psi,Q}(\eta\sup\tau)^{p-1}$。再送 $\eta,\epsilon\downarrow0$。这里没有用模板的高阶半范数作最终上界。

结合 (4) 即得 (1)。整个论证利用两空间维的块数平方与范数中的一次长度相抵后，贴壁指数仍严格大于一。若 $\tau$ 无界，第二种次序中的模板及块数不再有上述共同控制，本稿未涵盖此情形。

[annulus]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/annulus.md
