# 梯形公式的余项给出真面三阶读数

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[纵向二次权 (1)–(10)](longitudinal.md)、[动量 (3)–(7)](momentum.md)、[单点能量转移 (3)](gradient.md)、03 端[面上密度 (1)–(4)][score]和 05 端[应力迹稿 (2)–(4)][trace]及其候选前提。工作于任意一枚实际切线 $X$。$A$ 为时间生成元，$\mathscr C$ 是法向双位移的真面密度。

## 结论

对光滑紧支实面窗 $f$，写 $d=z-y$，令
$$
 \begin{aligned}
    W_f(y,z)&=\tfrac12(\nabla f(z)-\nabla f(y))\cdot d
                  -\tfrac14 d^\top(\nabla^2 f(y)+\nabla^2 f(z))d ,\\
    Z_X(f)&=-\mathscr C(W_f) .
 \end{aligned}                                                       \tag{1}
$$
$W_f$ 是一半的线段积分减去两端梯形求积，即对 $d^\top\nabla^2 f(y+td)d$ 在 $[0,1]$ 上作比较。特别地 $W_f$ 在对角有四次零点。下文以 $|d|$ 的光滑二幂分割定义 (1)，在实际真面二次空间收敛，和与分割无关。更精确地有
$$
 \boxed{\begin{aligned}
            \|Z_X(f)\|_2^2 &\asymp\|f\|_{\dot H^3}^2,\\
            \|A^{-1}Z_X(f)\|_2^2 &\asymp\|f\|_{\dot H^2}^2,\\
            \lim_{a\downarrow0} E[Z_X(f)U_{33}(g,a)]
               &=\int\overline{\widehat f(k)}\,\widehat g(k)
                    \mathcal P_X(k)\frac{d^2k}{(2\pi)^2}.
 \end{aligned}}                                                      \tag{2}
$$
常数对全部切线统一。$g$ 为任意光滑紧支实面窗，$U_{33}$ 是双法向应力的真面预测，$\mathcal P_X$ 为[纵向稿 (2)](longitudinal.md)的严格五阶符号。这里允许 $f,g$ 重叠。

任取面磁窗乘积 $P=\prod_i \xi(\phi_i)$，用[03 密度稿][score]的分离磁矩 $S_n$ 和共面法向导数 $D_{ij}$，有
$$
                    E[Z_X(f)P]
      =-\tfrac12\int\sum_{i\ne j} W_f(x_i,x_j)
                 D_{ij}S_n(\mathbf x)\prod_i\phi_i(x_i)\,d\mathbf x .
                                                                    \tag{3}
$$
若 $D$ 是与 $f$ 支撑隔正距的任意开面片，则 $E[Z_X(f)\mid\xi_D]=0$。不必用直线隔开。即使这条切线已具尺度律，(2) 的下盖仍成立，因而单凭这类零值不能把 $Z_X(f)$ 视作任意一侧楔的实局域向量。

## 每个频率下的对称化

令 $r=|k|>0$，$n=k/r$，$p_k(d)=e^{-ik\cdot d}-1+i k\cdot d+(k\cdot d)^2/2$。设 $\chi_s(d)=\chi(|d|/s)$ 构成二幂分割，$\omega_s$ 为半宽 $O(s)$ 的固定形状光滑概率权。对支在 $s$ 环的光滑函数 $a$ 定义
$$
       C_k[a]=
          \mathscr C\big(e^{-ik\cdot y}\omega_s(y)a(z-y)\big)_k .
$$
右边在水平动量 $\mathcal K_k$ 中读。由[动量稿中面窗消去](momentum.md#面窗的消去)，它与 $\omega_s$ 无关。把 $a(d)$ 换为 $e^{-ik\cdot d}a(-d)$ 不变。这是交换 $y,z$ 后平移起始权，或对该权作平移积分再换元。为核验后一个等式，可取半宽 $R\gg s$ 的概率权 $\omega_R$。交换后将 $\omega_R(z)$ 换成 $\omega_R(y)$，代价在该纤维为 $O_{k,a,s}(s/R)$。确实 $y$ 侧分成 $O((R/s)^2)$ 枚半宽 $s$ 的片，单片上两权之差及任意固定阶尺度导数至多 $C s R^{-3}$，由[动量稿 (3)、(6)](momentum.md)的固定分离片估计可逐片求和。让 $R$ 趋无穷即得。

因此 $C_k[\chi_s p_k]=C_k[\chi_s p_k^{\rm sym}]$，其中
$$
       p_k^{\rm sym}(d)
          =\tfrac{i}{2}(k\cdot d)(1-e^{-ik\cdot d})
                +\tfrac14(k\cdot d)^2(1+e^{-ik\cdot d}) .
$$
这个表达式是将 $f(x)=e^{-ik\cdot x}$ 代入 (1) 后除去 $e^{-ik\cdot y}$。记 $Z_s(k)=-C_k[\chi_s p_k]$。存在 $\eta>0$ 使
$$
          \|Z_s(k)\|_k\le C r^3\min(rs,(rs)^{-\eta}).               \tag{4}
$$
先用 $s$ 为长度单位。双位移的量纲为长度的负二次，起始权为概率密度另付两次，取水平动量范数退回一次，故按无量纲权的上盖再乘 $s^{-3}$。当 $rs\le1$，$\chi_s p_k^{\rm sym}$ 的固定阶尺度导数都受 $C(rs)^4$ 控制，故按[动量稿 (3)](momentum.md)的片迹展开得 $C s^{-3}(rs)^4$。当 $rs\ge1$，将相位保留，不对它取多阶导数。$p_k^{\rm sym}$ 的两类项分别以 $y$ 或 $z$ 为起点调制，去掉调制的其余部分在单位环的各固定阶费用至多 $C(rs)^2$。由[动量稿 (6)](momentum.md)的单端调制证明，得上盖 $C s^{-3}(rs)^{2+1-\eta}$。该处 $\eta$ 只须严格为正，来自单端偶块和片迹尾的插值。

于是 $Z(k)=\sum_s Z_s(k)$ 在 $\mathcal K_k$ 绝对收敛，范数至多 $C r^3$。第 $s$ 档的实际面读数 $-\mathscr C(\chi_s W_f)$ 在动量 $k$ 的像正是 $\widehat f(-k)Z_s(k)$，由 (1) 中两端分别取面窗 Fourier 变换即可。按[动量稿 (7)](momentum.md)的水平谱反演和 (4) 的共同上盖，得到 (1) 的二次收敛与 (2) 的两个上盖，后者还用 $\Lambda_k\ge r$。全和可用环带的重叠细分交换次序，故独立于分割。也可直接用 (3) 与稠密性。确实逐档使用[03 密度 (1)][score]，对角处 $W_f=O(|d|^4)$，$|D_{ij}S_n|$ 由 $C |d|^{-2-2\beta}$ 乘剩下的磁矩上盖，$\beta<3/4$。故磁窗支撑允许相交，极限由支配收敛成立。最后对 $D$ 上的磁积 $W_f$ 总取零，按多项式稠密性得到条件期望。

## 单点能量的投影

用[纵向稿 (6)–(8)](longitudinal.md)的 $P_0(a)=\lim_{t\downarrow0}v_0(a,t)$ 和 $D_n(k)=r^{-2}P_0(p_k)$。$J_k$ 为[能量转移 (3)](gradient.md)的等距嵌入。对支在一枚环上的 $a$ 有
$$
                  \Lambda_k^{1/2}J_k^*P_0(a)=-C_k[a].              \tag{5}
$$
验证时取正高度紧支有界翻号偶读数 $F$，$u_F$ 为其真面预测。按[应力迹稿 (2)–(4)][trace]，对 $y$ 的任意紧支面窗及以 $y$ 为中心的该环权有
$$
     \int b(y)(P_y(\overline a(\cdot-y)),v_y(F))\,d^2y
        =-E\big[u_F\,\mathscr C(b(y)a(z-y))\big].
$$
可先用分离片积的张量权，再作 Fourier 级数逼近。置 $b(y)=e^{ik\cdot y}\omega_s(y)$，取 $a$ 的共轭代入此式，$F$ 改为 $\tau_x F$，乘 $e^{-ik\cdot x}$ 对 $x$ 积分。令 $x'=x-y$，得到
$$
        (P_0(a),J_k\Lambda_k^{1/2}(u_F)_k)
                                =-(C_k[a],(u_F)_k)_k.
$$
左边用 $\|v_y(\tau_x F)\|\le C_F(1+|x-y|)^{-3}$，右边用固定分离片的局部展开，均绝对可积。$F$ 可取任意正高度移动后的有界局部面读数，其预测张成 $\Lambda_k^{1/2}$ 的图核。故上式给出 (5) 的取域和等式。

在 (5) 取 $a=\chi_s p_k$。由[纵向稿 (6)–(7)](longitudinal.md)，$\sum_s P_0(\chi_s p_k)$ 以范数绝对收敛到 $r^2D_n(k)$。这里用未对称化的三次零点就足够。另一方面 (4) 用过对称化的四次零点。由闭图，
$$
             \boxed{\quad
                Z(k)=r^2\Lambda_k^{1/2}J_k^*D_n(k).
              \quad}                                                \tag{6}
$$
从[纵向稿 (8) 之后](longitudinal.md)得
$$
                   \|\Lambda_k^{-1/2}Z(k)\|_k^2\asymp r^5 .
$$
又有 $\|Z(k)\|_k\le C r^3$，用 $\Lambda_k\ge r$ 及 $\|\Lambda_k^{-1/2}Z(k)\|_k^2\le\|\Lambda_k^{-1}Z(k)\|_k\|Z(k)\|_k$ 得两项下盖。谱反演给 (2) 前两行。

最后以 $L(k,a)=r^{-2}J_k\Lambda_k^{1/2}U_{33}(k,a)$，则
$$
       (Z(k),U_{33}(k,a))_k=r^4(D_n(k),L(k,a))
                   \longrightarrow\tfrac12r^4\|D_n(k)\|^2.
$$
按[纵向稿 (8)](longitudinal.md)，上式有共同 $Cr^5$ 上盖。由此得到 (2) 末行，无需为 $U_{33}(g,a)$ 的未加权范数取一致上盖。

## 反射检验的边界

设 $\nu$ 为任意有限伸缩不变概率。由 (1) 的换元和正交不变性，存在严格正的常数 $c_Z,c_Y$ 使
$$
 \begin{aligned}
     \int E[Z_X(f)Z_X(g)]\,d\nu(X)
                      &=c_Z\langle f,(-\Delta)^3g\rangle ,\\
     \int E[A^{-1}Z_X(f)\, A^{-1}Z_X(g)]\,d\nu(X)
                      &=c_Y\langle f,(-\Delta)^2g\rangle .
 \end{aligned}                                                      \tag{7}
$$
事实上两份有界测量的纤维范数平方在以 $s$ 作长度单位后分别为原切线动量 $k/s$ 的值乘 $s^6,s^4$。可测性按上面各个固定环的片迹及动量积分逼近，逆时间可再取正谱截断。积分后的两个符号因而分别是 $|k|^6,|k|^4$ 的常数倍，严格上下界见 (2)。如果 $X$ 本身有尺度律，就可逐条使用 (7)。

例如令 $f\ne0$ 为紧含在右半面的实光滑窗，$\theta$ 为关于边界直线的反射，$g=f\circ\theta$。则 (7) 的两行都为零。若某一行对应的向量 $v_X(f)$ 在几乎处处的切线上属于右楔的标准实子空间，则该行的被积项应严格正。确实设右楔模算子为 $\Delta_W$、反酉为 $J_W$，取其在实真面向量上作用为 $\theta$ 的约定。真面读数实且反射协变，故 $J_W v_X(f)=v_X(g)$。由标准实子空间的定义，配对为 $\|\Delta_W^{1/4}v_X(f)\|^2$。模算子无核，(2) 保证向量非零。若 $i v_X(f)$ 属于该实子空间，则原配对严格负，同样矛盾。此段只需上述标准实子空间与反射识别，若使用实时间网可另取[楔稿][wedge]的候选输入。尤其 (3) 对**所有**隔开面记录的零值和 (7) 的局部二次矩可以同时存在，二者不能代替楔条件。

**范围与版本**　这里未证[真面能量域稿](domain.md)的迹场 $N_X$ 有任一种楔性质。$Z_X$ 属于纵向应力，严格下盖在固定点上仍成立。所用纵向稿 1c774a97340c、动量稿 3f67773d006d、能量转移 fd9b5342e7e9、03 面上密度 bc55c2e17b0a、05 应力迹 dc3a89fab85f。

[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[trace]: ../../20261211-ising-c4-05/energy/trace.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
