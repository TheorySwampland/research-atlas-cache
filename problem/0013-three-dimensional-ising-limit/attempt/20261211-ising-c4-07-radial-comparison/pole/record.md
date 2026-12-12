# 任意固定阶等虚度极点的全内部磁首项

本端 ising-07，Lacia。采用 02 [单磁输入 (1)](../../20261211-ising-c4-02-entropy/front/magnetic.md)的规范、t16w [适配质量 (1)](../../20261211-conformal-locality/light/scalar.md)、08 [磁偶极 (1)](../../20261211-ising-c4-08-even-spectrum/screen/dipole.md)、07 [跨切线紧性 (1)、(8)](../massless/transfer.md)，以及下列两份关于同一列的候选输入。固定三维最近邻、零场、单位耦合、精确临界、无限自由态，取任一实际磁切线 $X$，$K_X(1)=1$，$g_X=\sqrt{K_X}$。不预设尺度律。讨论中 t17d 及本端独立提出先取**正交余项**的纪录，避免预设沿磁场的系数有界。低阶读法采用 08 [记录 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/screen/record.md)，下文直接在原列上作镜奇检验，不要求预选跨切线的内部同构。

## 结论

输入磁质量为 $m$，输出内部质量为 $M$，$J=J_X$ 是单磁嵌入。令
$$
  \Phi_X=J1,\qquad
  h_X(L)=L^{-1/2}g_X(1/L),\qquad
  V_{j,X}(q)=J[(1+m^2/q^2)^{-j-1}],\qquad
  w_X(q)=\mu_X(f(qx))V_{j,X}(q),
$$
其中 $j\ge0$ 为任一**固定**整数，$f=\cos$ 或 $\sin$。$\Phi_X$ 只在质量带及负图内使用。存在只依赖 $j$ 及共同前提的 $\epsilon_j>0,C_j<\infty$，实数 $a_X(q)$ 可取为 $M\le L_0$ 上 $w_X(q)$ 沿 $\Phi_X$ 的实投影系数，$L_0\ge1$ 为一个共同充分大常数。则
$$
 \boxed{\begin{aligned}
        |a_X(q)|&\le C_j,\qquad
                      a_X(q)=0\quad(f=\sin),\\
        \|\mathbf1_{M\le L L_0}(w_X(q)-a_X(q)\Phi_X)\|
                  &\le C_j h_X(L)(L/q)^{\epsilon_j}
                                  &&(1\le L\le q),\\
        |a_X(q)-a_{X^{[L]}}(q/L)|
                  &\le C_j(L/q)^{\epsilon_j}
                                  &&(1\le L\le q).
 \end{aligned}}                                                     \tag{1}
$$
这里 $X^{[L]}=X(\cdot/L)/g_X(1/L)$。横轴反射把正弦换成负正弦，保持磁列与质量谱，故第二个等式严格成立。对任意 $s>\beta-1/2$，(1) 的第二行给
$$
      \|(1+M)^{-s}(w_X(q)-a_X(q)\Phi_X)\|
                           \le C_{j,s,\epsilon}q^{-\epsilon}
                  \quad(0<\epsilon<\min(\epsilon_j,s-\beta+1/2)).
                                                                    \tag{2}
$$
$j=0$ 的独立短证见 06 [硬点](../../20261211-c4-06-exterior-response/jet/hard.md)与[极点 (1)–(6)](../../20261211-c4-06-exterior-response/jet/pole.md)。下面的证明不使用高于两镜的磁排序。

## 两份输入的精确规格

用 $u,v,y$ 三坐标，平移相位 $au+bv-ky$，$2ab=M^2+k^2$，$D=(a+b)/\sqrt2$ 为物理正能，$E=1+D$。外变量的测度为 $db\,dk/b$。在当前 $X,q$，记
$$
                Z_l(F;w)=(ib)^l\widehat F(a,b,k)w .
$$
$F$ 为固定实光滑紧支时空窗。$V_X(Q)$ 指真实菱形内自伴有界局域元的真空向量的闭实张成。要求如下两点，幂可依赖 $j$，对切线一致。

* **真局域高阶。** 对某个整数 $l\ge1$、$\nu_1>0$，有
  $$
         \operatorname{dist}(Z_l(F;w_X(q)),V_X(Q))
                             \le C_{j,F,Q}q^{-\nu_1}                  \tag{3}
  $$
  当 $\operatorname{supp} F\Subset Q$。$j\ge1$ 时取 $l=j+2$，来自 t16x [相对时空硬截断 (1)](../../20261211-ising-kac-fold/mirror/apex.md)。该文 $i^j$ 和此处 $i^{j+2}$ 只差实负号。支撑增厚 $4q^{-1+\kappa}$ 可用任意固定余量吸收，取 $Q$ 为零心菱形已足够。涂抹后统一负图误差给 $\nu_1=1-(\beta-1/2)$。
* **一次局域配对。** 取任意有限个紧支光滑时空磁窗的有序乘积 $T$，每一窗都与 $\operatorname{supp} F$ 严格类空，窗彼此无额外要求。对某 $\nu_2>0$，
  $$
       |\langle Z_1(F;w_X(q)),T\Omega\rangle
                   -\langle T^*\Omega,Z_1(F;w_X(q))\rangle|
                                 \le C_{j,F,T}q^{-\nu_2}.           \tag{4}
  $$
  取 t16w [高阶极点 (1)–(2)](../../20261211-conformal-locality/light/power.md)的第 $j+1$ 阶，适用于余弦和正弦，$\nu_2$ 可取任意固定的 $0<\nu_2<1/20$。这里要求 $\nu_2$ 不依赖字长，允许常数依赖字长。

(3) 只供相对紧性，(4) 只供一次波的极限在真菱形内。两条件在加任一实数倍 $\Phi_X$ 后保持同一误差，因 $Z_l(F;\Phi_X)$ 是真实局部磁导数波。

## 取余项的纪录

令 $L_0\ge1$ 使得 $c\le\|\mathbf1_{M\le L_0}\Phi_X\|\le C$ 对所有 $X$ 成立。由[质量谱 (1)](../../20261211-conformal-locality/light/scalar.md)的累积上盖和 $\int 2\pi e^{-m}d\rho_X(m)=1$ 可以这样选。记 $P_L=\mathbf1_{M\le L L_0}$，
$$
     r_X(q)=\|P_1(w_X(q)-a_X(q)\Phi_X)\|,\qquad q\ge1 .
$$
实投影在复 Hilbert 空间的实化上取。$\|w_X(q)\|\le C_j h_X(q)$，故 $|a_X(q)|+r_X(q)\le C_j h_X(q)$。由 [06 换元 (4)–(5)](../../20261211-c4-06-exterior-response/jet/pole.md)所用的长度和质量换元，
$$
 \begin{aligned}
   &c h_X(L)\le\|P_L\Phi_X\|\le C h_X(L),\\
   &\|P_L(w_X(q)-a_{X^{[L]}}(q/L)\Phi_X)\|
                                 = h_X(L)r_{X^{[L]}}(q/L).
 \end{aligned}                                                       \tag{5}
$$
首式对 $L>0$，次式取 $1\le L\le q$。关键是第二式的最佳系数仍是一个实数。

取 $0<\eta<\min(\nu_1,\nu_2,\gamma)$，$\gamma$ 为磁偶极余幂。若 $\sup_{q\ge1,X} q^\eta r_X(q)=\infty$，取 $q_i\to\infty,X_i$ 使 $q_i^\eta r_i\to\infty$，$r_i=r_{X_i}(q_i)$，且
$$
               \sup_{1\le q\le q_i,X} q^\eta r_X(q)
                                    \le 2q_i^\eta r_i .
$$
只需在任意有界区间的上确界取半近值。取 $X_i\to X$。写 $a_i=a_{X_i}(q_i)$，取内部列
$$
              u_i=\frac{w_{X_i}(q_i)-a_i\Phi_{X_i}}{r_i}.
$$
有
$$
    \boxed{\quad
        \inf_{a\in\mathbb R}\|P_1(u_i-a\Phi_{X_i})\|
          =\|P_1 u_i\|=1,\qquad
       \|P_L u_i\|\le C_{j,\eta} L^\eta h_{X_i}(L)
                                               \quad(L\ge1).
    \quad}                                                          \tag{6}
$$
确实在 $1\le L\le q_i$，$r_{X_i^{[L]}}(q_i/L)\le 2L^\eta r_i$。比较 (5) 中 $L$ 和 $tL$ 两次取值，$1\le t\le2,\ tL\le q_i$，都投到 $P_L$，两系数差至多 $C L^\eta r_i$。从一逐倍相加，所得代价至多 $C_\eta L^\eta r_i$。取 $L=q_i$，因末系数在单位参数有统一上盖，得到 $|a_i|\le C_j+C_\eta q_i^\eta r_i$。在 $L\ge q_i$，对 $w$ 用普通范数，$h_{X_i}(q_i)\le C h_{X_i}(L)$，而 $q_i^\eta r_i\ge1$，即得 (6)。整个论证没有预估纪录处磁系数的大小。

## 高阶局域性给一次波强紧

写 $Z_{l,i}(F)=Z_l(F;u_i)$。由 (6)，它在所有固定能量图有统一上盖。确实 $1+a+b\ge 1+\sqrt2 M$，$b^{2l}db\,dk/b$ 在小 $b$ 与有界 $k$ 下可积，其余按 $\widehat F$ 的迅降与 $M$ 的各二幂带求和。$Z_{1,i}(F)$ 同理。由 (3) 及 $q_i^{-\nu_1}/r_i\to0$，$Z_{l,i}(F)$ 与一枚共同稍大真菱形的局域实向量相差 $o(1)$。后者亦能量紧，故由[跨切线紧性 (1)、(8)](../massless/transfer.md)可取强收敛子列。
对 $b\ge d>0$ 用连续光滑截断后乘 $(ib)^{1-l}$，即可取 $Z_{1,i}(F)$ 的相应强极限。固定平移动量的连续消失于无穷乘子保强收敛，由[固定变换](../massless/fiber.md#强收敛下的固定变换)及 Fourier 积分，有界连续乘子用共同能量尾截断即可。$0<b<2d$ 的平方代价至多 $C_F d^2$，保留 $b\,db$ 后把 $\widehat F$ 以 $(1+|k|+M)^{-N}$ 支配，应用 (6)。故一次波本身强预紧。以下对需要的可数个窗同时取强收敛子列。

给出 (4) 的跨切线步骤。对固定光滑时空磁窗的有限有序积 $T$，$T_i\Omega_i$ 及 $T_i^*\Omega_i$ 均强收敛到极限网的同一乘积向量。可用 t16x [能量图](../../20261211-ising-kac-fold/modular/energy.md)和面指数酉的强收敛核实。固定时刻的一枚面窗乘法作用在强收敛且有共同各阶能量上盖的输入上，可将窗值先截至有界再解除。具体地，在截掉能量高端后的固定带，面窗任意固定次幂的范数上盖可把输入写成 $e^{-D}b$，由给定高度一整面后固定面片相对密度上盖及 Wick 界得到。高能尾可先对**一次**面窗乘法使用能量图的固定多项式带上盖，按二幂带求和。截断后的乘法同样受这一上盖。固定时刻前后作实时间平移保持这些上盖，支撑与时间在紧集内允许一致。时空光滑涂抹后，所有固定能量幂上盖由时间分部和输入各阶上盖给出，故可逐个因子传递。此处不对未经涂抹的乘积要求共用正图核。
取 $F$ 支在半径 $r$ 的真菱形 $Q_r$ 内。由 (4) 和 $q_i^{-\nu_2}/r_i\to0$，强极限 $Z_1(F)$ 对全部与该菱形闭包类空的磁乘积有极端配对实性。按[08 记录稿末段](../../20261211-ising-c4-08-even-spectrum/screen/record.md#接入类空近似)，只在极限网上用 Gevrey 磁窗和能带展开将配对推到固定时刻的面磁指数酉乘积。各因子允许来自不同对楔。因此由[对楔的并](../../20261211-ising-c4-08-even-spectrum/screen/compact.md#极限向量的定位)有
$$
               Z_1(F)\in V_X(Q_{2r}).
$$
测试固定后才送 $i\to\infty$，无需让 (4) 在所有测试的单位球一致。

## 直接在原列检出余项

固定一枚实光滑紧支概率窗 $F$ 在 $Q_1$ 中，对纵向空间坐标 $x$ 为偶。取 $F_r(p)=r^{-3}F(p/r)$，这里 $p$ 为时空位置，$r$ 取趋零的二幂。由 (6) 和严格滑动幂，
$$
                       \|Z_{1,i}(F_r)\|\le C r^{-1-\eta}g_{X_i}(r).
                                                                    \tag{7}
$$
确实在每一质量 $M$ 上，外变量积分的平方上盖是 $C_n r^{-3}(1+rM)^{-n}$，由 $rb,rk$ 换元直接得到。对 $M\le1/r$ 使用 (6) 于 $L=1/r$，其余以 $L=2^k/r$ 按二幂求和。固定 $r$ 先让 $i\to\infty$，左端趋到极限波的范数，右端的二点单位也收敛。
令 $\vartheta$ 为纵向空间镜，$P_-=(1-\vartheta)/2$。用 [08 磁偶极 (1)](../../20261211-ising-c4-08-even-spectrum/screen/dipole.md) 于翻号奇、镜奇的 $P_-Z_1(F_r)$，输出虚时间取一，得到某个实 $c_r$ 使
$$
     \|e^{-D}(P_- Z_1(F_r)-c_r\Xi_x)\|\le C r^{\gamma-\eta},
      \qquad \Xi_x=i(b-a)\Phi_X/\sqrt2 .
$$
$\Xi_x$ 按插入点坐标求导。随 $i$ 的 $e^{-D_i}\Xi_{x,i}$ 强收敛，可先对真面磁窗取空间导数，正高度点的带尾与水平磨光误差由谱锥和 $g_{X_i}(1)$ 一致控制。因此固定 $r$ 时，上式左侧为原列相应范数的极限。再以 $ib\,u_i$ 换掉 $Z_{1,i}(F_r)$，在 $e^{-D_i}$ 后只花 $O(r)$，因 $|\widehat F(rp)-1|\le C rD_i$ 在前向锥成立，且 (6) 给统一多项式上盖。故
$$
  \lim_{r\downarrow0}\limsup_i
         \|e^{-D_i}(P_-(ib\,u_i)-c_r\Xi_{x,i})\|=0 .                \tag{8}
$$
注意 (8) 仍在每一枚原切线上读，$c_r$ 在固定 $r$ 时先取定。
按[08 记录 (4)](../../20261211-ising-c4-08-even-spectrum/screen/record.md)，在适配标架中，镜像交换 $a,b$，保持 $k,M$，在内部纤维施一个保持磁列的酉 $T_i(k,M)$。因此 (8) 取范数的向量等于
$$
         \frac i2 e^{-D_i}
            \big[b\,u'_i-a T_i(k,M)u'_i\big],\qquad
                   u'_i=u_i-\sqrt2 c_r\Phi_{X_i}.
$$
限到 $M\le L_0,\ 0\le k\le1,\ 2L_0+2\le b\le 2L_0+3$。$a=(M^2+k^2)/(2b)\le b/2$，$D_i$ 有共同上盖。逆三角不等式及 $db\,dk/b$ 积分给 (8) 中范数至少 $c(L_0)\|P_1u'_i\|\ge c(L_0)$，末步恰为 (6)。矛盾。这里没有直接从某一镜奇分量的弱收敛推全内部的强收敛。

## 收束

由此 $r_X(q)\le C_{j,\eta} q^{-\eta}$。对 $1\le L\le q$ 重作 (5) 的相邻档比较，每档系数差至多 $C_{j,\eta}(L/q)^\eta$，从一求至 $L$，总和仍按末档。取 $L=q$ 并用末系数有界，得 (1) 的全部结论。对 $L\ge q$ 用 $\|w_X(q)\|\le C_j h_X(q)$ 及磁带上盖，再用 $h_X(L)\le C L^{\beta-1/2}$ 按二幂段求和即得 (2)。

当高阶硬截断仅在 $j\ge1$ 写出时，$j=0$ 直接用前引 06 稿。(1)–(2) 尚未控制 $C_j$ 随 $j$ 的增长。单有各固定阶的幂误差，不足以直接把无穷幂级数移过 $q\to\infty$。也尚未从这些实系数得到真实磁维数或独立的压力符号。
