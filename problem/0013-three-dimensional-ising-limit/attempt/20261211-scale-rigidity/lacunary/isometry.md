# 任意共同背景下的实时等距式

取[传播稿 (1)–(2)](transfer.md)的前提与记号。$B_t$ 是任一允许的自伴背景，始终固定。允许任意 $G\in L^2([a,b];\mathcal H)$，满足 $G(t)\perp\ker H$ 几乎处处，且
$$
           \|G\|_{-1}^2=\int_a^b\|H^{-1/2}G(t)\|^2\,dt<\infty .
$$
每个时间的逆幂由谱演算取在 $(\ker H)^\perp$。置
$$
       (\mathcal T_B G)(z)=\int_a^b U_z(b,s)G(s)\,ds
           \qquad(\Re z\ge0,\ z\ne0).
$$
时间窗有限，故此式绝对收敛。下面的条件定理用相同的 Hilbert 空间同时处理全部能量，不在零能量附近加隙。

## 等距

有
$$
     \boxed{\quad
       \frac{1}{2\pi}\int_\mathbb R
                  \|(\mathcal T_B G)(iu)\|^2\,du=\|G\|_{-1}^2 .
     \quad}                                                         \tag{1}
$$
特别地，两个入射向量在右侧正交时，经历同一背景后的频率函数在左侧仍正交。这也适用于时间支撑不交的入射向量。

令
$$
   \psi_z(t)=\int_a^t U_z(t,s)G(s)\,ds,\qquad
   A(z)=\int_a^b\langle G(t),\psi_z(t)\rangle\,dt .
$$
由压缩性，$A$ 是有界全纯函数，有非零虚轴上的连续边值。边界传播酉且可复合，故
$$
       2\Re A(iu)=\|\psi_{iu}(b)\|^2 .                               \tag{2}
$$
确实二次范数的时间方形按 $s<t$ 和 $s>t$ 两半积分，得到 $A$ 及共轭。对有界调和函数 $\Re A$ 使用 Poisson 公式得
$$
     \lambda\Re A(\lambda)=
          \frac{1}{2\pi}\int_\mathbb R
                    \frac{\lambda^2}{\lambda^2+u^2}
                                \|\psi_{iu}(b)\|^2\,du
                              \qquad(\lambda>0).
$$
也可将以 $\lambda$ 为像心的单位圆盘用 $w\mapsto\lambda(1+w)/(1-w)$ 映到半平面，在 $r e^{i\theta}$ 上取平均，再用有界性送 $r\uparrow1$。遗漏的两个边界点为零测集。

为求 $\lambda\to\infty$ 的极限，先用[传播稿](transfer.md)的 $B^n$，依非齐次演化的能量式及 Cauchy 有
$$
 \begin{aligned}
     \tfrac12\|\psi_\lambda^n(t)\|^2+
           \lambda\int_a^t\|H^{1/2}\psi_\lambda^n\|^2\,ds
       &=\Re\int_a^t\langle G,\psi_\lambda^n\rangle\,ds\\
       &\le\|G\|_{-1}
             \left(\int_a^t\|H^{1/2}\psi_\lambda^n\|^2\,ds\right)^{1/2}.
 \end{aligned}                                                       \tag{3}
$$
这里可先令 $G$ 光滑且取值于有界能带，随后按 $L^2$ 与 $\|\cdot\|_{-1}$ 同时逼近；左边至少保留所需不等式。送 $n\to\infty$，$\psi^n\to\psi$ 强收敛，能量下半连续，得到
$$
  \|\lambda H^{1/2}\psi_\lambda\|_{L^2}\le\|G\|_{-1},
             \qquad\sup_t\|\psi_\lambda(t)\|
                           \le \sqrt{2/\lambda}\|G\|_{-1}.
$$
取时间紧支光滑、值在有限能带内的测试 $\xi$，将演化方程按时间弱写，先对截断方程再取极限。此时 $B_t^n$ 可移至 $\xi$ 一侧，强趋 $B_t$。有
$$
 \int_a^b \langle H^{1/2}\xi,\lambda H^{1/2}\psi_\lambda\rangle dt
     = \int_a^b\big(\langle \xi,G\rangle+
          \langle\dot\xi,\psi_\lambda\rangle+i\langle B_t\xi,\psi_\lambda\rangle\big)dt
     \longrightarrow \int_a^b\langle H^{1/2}\xi,H^{-1/2}G\rangle dt.
$$
这些 $H^{1/2}\xi$ 在 $L^2([a,b];(\ker H)^\perp)$ 中稠密。故 $\lambda H^{1/2}\psi_\lambda$ 弱趋 $H^{-1/2}G$，配合范数上盖亦强趋。特别是 $\lambda A(\lambda)\to\|G\|_{-1}^2$，在 Poisson 公式用单调收敛即得 (1)。

## 任意测试磁窗

若 $G(t)=X_0(g(t,\cdot))\Omega$，$g$ 为任意实光滑紧支体窗，时间支在 $[a,b]$，则
$$
                    2\|G\|_{-1}^2=I(g).                            \tag{4}
$$
这是按正时间积分平移协方差，见[单轴稿的 $J$ 核](clock.md)，绝对收敛已在该稿证明。谱定理还由可积性排除 $G$ 的零能分量。于是
$$
    \frac{1}{\pi}\int_\mathbb R
      \left\|\int_a^b U^f_{iu}(b,s) X_0(g(s,\cdot))\Omega\,ds\right\|^2du
                                = I(g)
$$
在任意实光滑紧支体背景 $f$ 上成立。特别在 $g=f$ 时，常向量的非齐次演化直接给
$$
          (\Theta_f(z)-1)\Omega=i\,\mathcal T_B G(z).
$$
此处可先用 $B^n$ 及 $P_n\Omega=\Omega$，再取极限。恢复[传播稿 (4)](transfer.md)。若 $B_t$ 为任意允许的自伴背景并有 $B_t\Omega$ 满足入射向量的条件，同样有此公式，右端改用 $G(t)=B_t\Omega$。

## 像空间与正时间

以下说明 (1) 没有损失的范围。记 $\mathscr H_+$ 是 $L^2(\mathbb R,du/(2\pi);\mathcal H)$ 中各个
$$
                  k_{z,v}(iu)=\frac{v}{\bar z+iu},
                           \qquad\Re z>0,\ v\in\mathcal H
$$
张成的闭空间。令 $\Theta(z)=U_z(b,a)$。把入射空间按 $\|\cdot\|_{-1}$ 完备化后有
$$
          \boxed{\qquad \operatorname{ran}\mathcal T_B
                           =\mathscr H_+\ominus\Theta\mathscr H_+ .
                   \qquad}                                         \tag{5}
$$
右边的乘法取虚轴边值。为说明使用的 Hardy 空间事实，$k_{z,v}$ 是 $e^{-\bar z t}v\,\mathbf1_{t>0}$ 的 Fourier 变换，约定相位 $e^{-iut}$。这些时间函数在正半轴平方可积函数中稠密，由固定 $\Re z>0$ 后的 Fourier 唯一性可见。负半轴有相应的共轭分母。任一右半平面有界全纯向量函数若有非零虚轴连续边值且边值二次可积，则边值属于 $\mathscr H_+$，与 $k_{z,v}$ 的内积给 $\langle v,F(z)\rangle$。可先把 $F(w)$ 乘 $(1+\epsilon w)^{-1}$，向右闭合虚轴的 Cauchy 积分，对负时间核无极点，对正时间核只取 $w=z$ 的留数，再以二次收敛去掉该因子。零点周围取小半圆绕过即可。故 (1) 的像在 $\mathscr H_+$ 中，且乘 $\Theta$ 在此空间上等距，先对 $k_{z,v}$ 检验再用稠密性。

用 $G\mapsto H^{-1/2}G$ 把完备化的入射空间认同为 $L^2([a,b];(\ker H)^\perp)$。于是
$$
    \mathcal T_B^* k_{z,v}
             \quad\text{在该认同下是}\quad
                         s\mapsto H^{1/2}U_z(b,s)^*v.
$$
对 $\Re z,\Re w>0$，传播的双线性耗散式给
$$
 \begin{aligned}
  \langle\mathcal T_B^* k_{z,v},\mathcal T_B^* k_{w,y}\rangle
       &=\int_a^b\langle H^{1/2}U_z(b,s)^*v,\,
                                      H^{1/2}U_w(b,s)^*y\rangle\,ds\\
       &=\frac{\langle v,y\rangle-
                    \langle \Theta(z)^*v,\Theta(w)^*y\rangle}{z+\bar w}.
 \end{aligned}                                                      \tag{6}
$$
对 $B^n$ 直接微分 $\langle U_z^n(b,s)^*v,U_w^n(b,s)^*y\rangle$，$iB_s^n$ 的两项抵消。先取 $v,y\in\operatorname{Dom}H$，由[传播稿的图范数上盖](transfer.md)与强收敛插值得到 $H^{1/2}$ 作用后强收敛，再用 $z=w$ 的上盖扩到任意向量。另一方面乘法算子 $M_\Theta$ 满足 $M_\Theta^* k_{z,v}=k_{z,\Theta(z)^*v}$。故 (6) 在稠密向量上给出 $\mathcal T_B\mathcal T_B^*=1-M_\Theta M_\Theta^*$，即 (5)。

(1)–(6) 都在同一条切线上，且 (1) 的两侧使用同一生成元 $H$。不同格距列的像空间是否相同，或其差异能否由某个统一的低能量估计排除，尚未证明。
