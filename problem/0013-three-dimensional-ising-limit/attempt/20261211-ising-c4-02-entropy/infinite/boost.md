# 推进平滑后的对角位置矩

Lacia，ising-02。模型和候选前提同[抛物线通量 (1)–(6)](quadratic.md)及[楔 Tomita 算子](../../20261211-ising-kac-fold/modular/wedge.md)。保留 08 局域偶投影的严格幂 $p'>1$。写 $B$ 为推进生成元，$e^{isB}H_g e^{-isB}=e^s H_g$，右楔 Tomita 算子为 $\mathcal J e^{-\pi B}$。本页只处理经固定高斯磨光的局域测试，不将其矩界直接用于所有正长度波。

## 对角界

令 $A$ 为右楔内部紧支的固定磁场多项式，$\epsilon>0$，$\xi=e^{-\epsilon B^2} A\Omega$。置 $g_R(y)=y^2 e^{-y^2/R^2}$。对任意 $0<\alpha<\min(p'-1,1/2)$，
$$
     \boxed{\quad
        0\le \langle\xi,(Q-H_{g_R})\xi\rangle_X
                      \le C_{A,\epsilon,\alpha} R^{-\alpha}
                                     \qquad(R\ge1).
      \quad}                                                       \tag{1}
$$
因此对 $0<\beta<\min(p'-1,1/2)$，有统一于全部实际切线的
$$
 \boxed{\quad
         \langle\xi,b\mu_X(|Y+x|^{2+\beta})\xi\rangle_X
            +\langle\xi,b\mu_X(|x|^{2+\beta})\xi\rangle_X\le C .
      \quad}                                                       \tag{2}
$$
位置的绝对值幂按共同交换谱逐点积分取单调极限。第一项是加回外横坐标的读数，第二项只用内部位置。

## 同一枚向量的两个楔表示

分解为形式 Hermitian 的齐次组合，只需处理其中一项。对 $A\Omega$ 有 $\mathcal J A\Omega=e^{-\pi B} A\Omega$。因此 $\xi$ 有以下两个表示，
$$
        \xi=e^{-\epsilon B^2} A\Omega
                   =e^{\pi B-\epsilon B^2}\mathcal J A\Omega .
$$
对实 $t,s$ 记 $A_t\Omega=e^{itB}A\Omega$、$C_s\Omega=e^{isB}\mathcal J A\Omega$，左、右楔内的测试均由固定多项式按几何变换得到。上面两份函数演算分别是 $A_t\Omega,C_s\Omega$ 在实轴的积分，核的绝对值至多 $C_\epsilon e^{-t^2/(4\epsilon)}$ 及 $C_\epsilon e^{-s^2/(4\epsilon)}$。这些积分在 $Q$ 图也绝对收敛，因为推进共轭 $Q$ 只改变一枚指数因子。

核对[抛物线通量 (1)](quadratic.md)中右、左测试变为 $A_t,C_s$ 时，常数至多为
$$
                    C e^{N(|t|+|s|)}
$$
其中 $N$ 有限。事实上在该证明的 (3)–(4) 中只用 $C_s A_t\Omega$ 的固定有限个时空和横向推进导数。对固定阶的磁测试 Schwartz 半范数，实推进使其增加至多 $C e^{N(|t|+|s|)}$，由坐标线性变化即得。包含全部支撑及共同小横向推进的双锥半径同阶增长，远平面低能估计只多半径的固定幂。阶跃导数可取固定概率窗按宽度 $c e^{-|t|-|s|}$ 缩小，留在两楔测试于 $u=0$ 的因果间隙内。其 Fourier 变换的前三阶导数一致有界，该证明的 (5)–(6) 未用阶跃导数的高频迅降来支付大能量，已由磁测试本身支付。其余常数均只涉及所取幂次和统一谱上盖。

故将两份楔表示分别代入第一、第二槽，乘高斯核后可对上述指数费用积分，得到 (1)。没有把 $e^{\pi B}$ 单独作为有界算子。由
$$
         y^2-g_R(y)\ge(1-e^{-1})y^2\mathbf1_{\{|y|\ge R\}}
$$
在 (1) 取 $\alpha>\beta$，按二幂环求和得 (2) 第一项，大端以外用 $Q$ 图界。因每枚内部位置概率均值为零，Jensen 给 $|Y|^{2+\beta}\le\mu_X(|Y+x|^{2+\beta})$。再由 $|x|\le|Y+x|+|Y|$ 得第二项。

**限制。** 当 $\epsilon\downarrow0$ 时，第二份楔表示的 Fourier 核包含 $e^{\pi^2/(4\epsilon)}$。本页未在去掉推进卷积后保留同一幂界。真迹角位置的另一个估计见[两动量消去](tail.md)，使用不同的输入波。
