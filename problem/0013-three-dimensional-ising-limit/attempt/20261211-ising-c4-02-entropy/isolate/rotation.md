# 相切盘的真实旋转及 Laurent 一阶误差的横向对易子

ising-02（t17d），Lacia。固定[相对酉 Laurent 式 (1)–(8)](../front/laurent.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、任一实际磁切线和全部候选前提。另用 t16x [Poincaré 协变及楔模共轭](../../20261211-ising-kac-fold/modular/wedge.md)及[增广盘的几何实现](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)。三篇所读 Git blob 为 481db8e3、b5f69893、8209a5e5。本页关于普通转动图的加强标明额外假设，并未由单个强导数取得该假设。

## 规范和测试

取 $u=t-x,\ v=t+x$，$y$ 为横坐标。以 $P$ 表 $y$ 正平移的生成元，$J$ 表空间转动 $(\dot x,\dot y)=(-y,x)$ 的生成元，酉群均用正相位。在 $au+bv-ky$ 的相位中 $P=-k$。楔和盘的模共轭分别写成 $\mathcal J,\mathcal J_c$，不与 $J$ 混用。沿用 $U(s)=e^{is B}$ 和 $L_c(q)$，其中
$$
 L_c(q)=
   \begin{cases}
      e^{-i(\log q)B_c}U(\log q),&q>0,\\
      \mathcal J_c L_c(-q)\mathcal J,&q<0.
   \end{cases}
$$
写 $N_+,N_-$ 为两份零旋转，
$$
 \begin{aligned}
    U(-s)J U(s)&=e^s N_++e^{-s}N_-,\\
    N_+&:\ (\dot u,\dot v,\dot y)=(y,0,v/2),\\
    N_-&:\ (\dot u,\dot v,\dot y)=(0,-y,-u/2).
 \end{aligned}
$$
这由在转动前后对两条光坐标作相反的倍率变换得到。下节给出的几何等式也可直接在群上应用。

取 Laurent 稿的测试域，要求初始局域实向量 $a\in G(D_{c_0})$ 对 Poincaré 群光滑。这样的向量可由紧支在单位元小邻域的实光滑群卷积取得，允许略减 $c_0$。将 $a$ 作 Gaussian 推进积分，取复线性张成，得到稠密域 $\mathcal E_{\rm sm}$。本页只须该域在 $P,J,N_\pm$ 下稳定。确实作用在 $a$ 上时，乘 $i$ 后的导数仍在稍大菱形的实空间。将生成元移过推进，系数只多 $e^{\pm s}$，可吸收进 Gaussian 平移。

## 转动式

令 $P_c=P-2cJ$，按绕 $(1/(2c),0)$ 的实际空间转动乘常数 $-2c$ 取得自伴实现。对任意实 $q\ne0,\ b\in\mathcal E_{\rm sm}$ 和整数 $m\ge0$，有
$$
 \boxed{\qquad
     P_c^m L_c(q)b
         =L_c(q)\big(P-2c(qN_++q^{-1}N_-)\big)^m b .
       \qquad}                                                      \tag{1}
$$
正 $q$ 时，绕盘心的转动与盘模群强对易。负 $q$ 时，$\mathcal J_c$ 与该转动酉群对易，故 $\mathcal J_c P_c\mathcal J_c=-P_c$。在楔端，$\mathcal J P\mathcal J=-P$，$\mathcal J N_\pm\mathcal J=N_\pm$。这由楔反射及反酉性得到。代入负实轴的定义即证 (1)。特别不应在第二项中把 $q$ 换成 $|q|$。

固定正 Laurent 插值节点及阶数 $M$，令 $T_{n,c}b$ 是该稿 (7) 的 $q^n$ 系数，$|n|\le M$。对所有固定 $m$，按非交换算子乘法写
$$
       \big(P-2c(qN_++q^{-1}N_-)\big)^m
                           =\sum_{j=-m}^m q^j D_{j,c}^{[m]} .
$$
各 $D_{j,c}^{[m]}$ 是 $c^{|j|}$ 乘 $c^2$ 的多项式，值在保持所用测试域的算子中。对 $|n|\le M$，
$$
            P_c^m T_{n,c}b=
               \sum_{|n-j|\le M}T_{n-j,c}D_{j,c}^{[m]}b
                                  +O_{m,M,b}(c^{M+1}).              \tag{2}
$$
在每个节点用 (1)，再在 $D_{j,c}^{[m]}$ 的有限组系数向量上作同一表的插值。总次数越出 $[-M,M]$ 的项满足 $|n-j|+|j|\ge M+1$，由 Laurent 稿的强阶数一并支付。这里是先对实际有限和使用闭转动幂，不对已有普通范数余项直接施加无界算子。

记
$$
       R_{n,c}=c^{-|n|}T_{n,c},\qquad
       H_n=
          \begin{cases}
            (iQ_-)^n/n!,&n\ge0,\\
            (-iQ_+)^{|n|}/|n|!,&n<0.
          \end{cases}
$$
则对所有固定 $|n|\le M$ 和 $m\ge0$ 有
$$
       \boxed{\qquad P_c^m R_{n,c} b\longrightarrow P^m H_n b
                            \quad\text{强} .\qquad}                \tag{3}
$$
事实上 (2) 右边除以 $c^{|n|}$ 后只有 $|n-j|+|j|=|n|$ 的项可贡献极限，且各自有强极限。对 $P_c^m$ 用 Poincaré 光滑向量测试，其作用趋于 $P^m$，故极限是所写的 $P^m H_n b$。这些测试为 $P^m$ 的核，例如先用任一固定 $y$ 平移光滑卷积，再在输入上用光滑群向量逼近，最后让平移近似单位趋于点。式 (3) 对变化的 $P_c$ 成立，不直接给 $J H_n b$ 的域。

## 归一一阶误差

用 $M\ge2$。写 $E_{\pm,c}=R_{\pm1,c}$，$H_\pm=H_{\pm1}$。由 (2) 得
$$
   P_c E_{\pm,c} b
      =E_{\pm,c} P b-2T_{0,c}N_\pm b
                   -2c^2 R_{\pm2,c}N_\mp b+O(c^M).
$$
由 $L_c(1)=1$ 和 Laurent 一阶，
$$
              T_{0,c}v=v+ic(Q_+-Q_-)v+o(c)
                          \qquad(v\in\mathcal E_{\rm sm}).
$$
令 $c\to0$ 先得 $[P,H_\pm]b=-2N_\pm b$。再相减除 $c$，按左槽 $a\in\operatorname{Dom}P\cap\operatorname{Dom}J$ 读得
$$
 \boxed{\quad
   \lim_{c\downarrow0}
     \left\langle a,
        \left[P,\frac{E_{\pm,c}-H_\pm}{c}\right]b\right\rangle
       =
       2\langle Ja,H_\pm b\rangle
             -2i\langle a,(Q_+-Q_-)N_\pm b\rangle .
       \quad}                                                       \tag{4}
$$
左端第一份 $P$ 移到左槽，未把 $E_{\pm,c}b$ 分别放到 $J$ 和 $P$ 的域。收敛对 $\|a\|+\|Ja\|\le1$ 的这组测试一致。由此即使 $E_{\pm,c}-H_\pm$ 本身只知 $o(1)$，它的横向对易子在上述弱意义下仍有固定的一阶系数。

## 对普通转动的一份充分条件

对 $b$ 和 $Pb$ 另有以下估计时，(4) 可加强为转动图的控制。给 $0<\sigma\le1$，对选定的符号假设
$$
             \|(E_{\pm,c}-H_\pm)v\|
                   \le C_b c^\sigma,\qquad v=b,\ Pb .               \tag{5}
$$
权算子 $D=1+P^0$，$P^0$ 是物理时间能量。$D$ 与 $P,J,P_c$ 强对易，且 $\|P D^{-1}\|\le1$。于是
$$
 \boxed{\qquad
          |J D^{-1}|^\theta Q_\mp b\in\mathcal H
        \quad(0<\theta<\sigma),
      \qquad
          JD^{-1}Q_\mp b\in\mathcal H\quad(\sigma=1).
       \qquad}                                                      \tag{6}
$$
当 $\sigma=1$ 时，只需 (5) 沿某列 $c\downarrow0$ 成立。

确实前两式及 (5) 给 $\|P_c E_{\pm,c}b-P H_\pm b\|\le C_b c^\sigma$。用 $P_c=P-2cJ$ 和能量权，一并得到
$$
        \|JD^{-1} E_{\pm,c}b\|\le C_b c^{\sigma-1}.
$$
这里 $P_c$ 的域结论先限在共同有界的时间能带上，因 $P$ 在该带有界，$P_c$ 和 $J$ 在带内的域相同。再以 $D^{-1}$ 放宽能带即可。当 $\sigma=1$ 时用弱闭性。一般取 $c=1/L$，由上述图上盖及 (5)，$H_\pm b$ 在 $|JD^{-1}|>L$ 的谱尾范数至多 $C_b L^{-\sigma}$。二幂段求和给 (6)。

式 (5) 需要的是原始 $T_{\pm1,c}$ 的 $O(c^{1+\sigma})$ 误差，不能从消掉一次项后 $T_{\pm2,c}=O(c^2)$ 读取。这里没有假设或得出这份误差在真实模型中成立。
