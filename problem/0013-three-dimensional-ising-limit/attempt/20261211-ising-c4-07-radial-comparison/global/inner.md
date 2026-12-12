# 逐原子有理相位的楔包含

本端 ising-c4-07，Lacia。在一条实际切线上，采用[原子拆分](sparse.md)、[奇次荷的高频选择 (2)–(4)](../chart/odd.md)及其上游候选输入。下面不假设有界质量带在楔算子下保持。内积右槽线性。

## 结论

光向动量 $b\ge0$，共轭的另一平移为 $a\ge0$。在光线位置的交换谱上令
$$
       l_y=b\,p(\{y\}),\qquad L_D=\sum_{y\in D}l_y ,
$$
$D$ 为 Borel 集，$p$ 已加回横向质心。只对 $l_y>0$ 的点求和。每个 $L_D$ 消灭真空，$\sum l_y\le b$，$e^{itL_D}$ 在 $t\ge0$ 向内，即其共轭使楔代数 $\mathcal N$ 映入自身。若高频选择的输入只取在翻号偶扇区，则对该扇区上的偶楔代数工作。

设 $B(x)$ 是闭上半平面无极点的有理函数，实轴上
$$
       |B(x)|=1,\qquad B(-x)=\overline{B(x)},\qquad B(0)=1 .
$$
对每个 Borel 集 $I$ 定义
$$
              V_{B,I}=\prod_{y\in I} B(l_y).
$$
乘积逐共同谱点绝对收敛，因 $|B(x)-1|\le C_B x$ 于 $x\ge0$。则
$$
    \boxed{\qquad V_{B,I}\mathcal N V_{B,I}^*\subset\mathcal N .
               \qquad}                                             \tag{1}
$$
这是酉的真包含关系，意指包含本身成立，允许等号。以下证明中只需 $B(x)=\int_{[0,\infty)}e^{itx}\,d\sigma(t)$，$\int(1+t)^2d|\sigma|(t)<\infty$ 及实轴上所列三个性质。有理情形作部分分式即可，各极点都在下半平面，高次极点只多付多项式。这里不要求 $\sigma$ 非负。$V_{B,I}$ 与对整个 $L_I$ 直接取 $B$ 的运算有别。

## 有限分割

先取有界 $I$ 及有限 Borel 分割 $\mathcal P$。对其每格 $D$ 令
$$
        T_D(A)=\int e^{itL_D} A e^{-itL_D}\,d\sigma(t),
        \quad T_\mathcal P=\prod_{D\in\mathcal P} T_D,
        \quad V_\mathcal P=\prod_{D\in\mathcal P} B(L_D).
$$
弱算子积分和有限乘积将 $\mathcal N$ 送入自身。各 $T_D$ 彼此交换。$V_\mathcal P$ 随最大格径趋零强星收敛到 $V=V_{B,I}$，证明只须在每个共同谱点先取有限多枚原子，它们最终各在不同格，再用 $B$ 一致 Lipschitz 和剩余原子总质量的上盖。

在 $A$ 的左、右谱坐标 $x,y$ 中，$T_D$ 乘 $B(x-y)$，故有
$$
 V_\mathcal P^* T_\mathcal P(A)V_\mathcal P
       = A+\sum_{\varnothing\ne S\subset\mathcal P}
                                   \left(\prod_{D\in S} R_D\right)(A),\qquad
          R(x,y)=B(-x)B(y) B(x-y)-1 .                              \tag{2}
$$
$R_D$ 表示用 $L_D$ 的左右乘法施以该核。等式可用下文的分离积分逐项定义，或先对 $L_D$ 作简单谱逼近。核在 $x=y$、$x=0$、$y=0$ 上都为零，有分解
$$
 R(x,y)=B(-x)B(y)\left(
     \int(e^{itx}-1)(e^{-ity}-1)d\sigma(t)
                    -(B(x)-1)(B(-y)-1)\right).                     \tag{3}
$$
因此它是一份 $f_\alpha(x)g_\alpha(y)$ 的有限变差积分，两个函数均连续，且
$$
       |f_\alpha(x)|+|g_\alpha(x)|\le C_B \min(1,x)\quad (x\ge0).
$$
在积分项两侧各除以 $1+t$ 即可。对固定 $\alpha$，两者在实轴光滑于零，且分别在每个有界段 Lipschitz。

## 两个能带的上盖

令 $E_s=\mathbf1_{b\le s}$。在 $b\le s$ 上，$\sum_D\min(1,L_D)^2\le s$。将 (2) 中格数为 $n$ 的部分记为 $R_{\mathcal P,n}(A)$。对两端 $E_s\xi=\xi,E_t\psi=\psi$，有
$$
 \boxed{\quad
      |\langle\xi,R_{\mathcal P,n}(A)\psi\rangle|
        \le \|A\|\|\xi\|\|\psi\|\,\frac{(C_B\sqrt{st})^n}{n!}.
       \quad}                                                       \tag{4}
$$
事实上改写为对有序互异格的和除以 $n!$，先固定 $n$ 个分离参数。在格组上用 Cauchy 不等式，左向量平方和由 $\langle\xi,(C_B^2\sum_D\min(1,L_D)^2)^n\xi\rangle$ 上盖，另一端同理，最后对参数积分。

## 一枚活跃格

固定有界 Borel 块 $J$。用宽 $h$ 的等长小格与 $J$ 求交，以统一的随机位移在 $[0,h)$ 上取平均，记该分割为 $\mathcal P_h(J)$。若 $A$ 有界且 $[a,A]$ 有界，则
$$
 \boxed{\quad \mathbf E\sum_{D\in\mathcal P_h(J)}
            \langle\xi,R_D(A)\psi\rangle\longrightarrow0
                \quad(h\downarrow0) .\quad}                        \tag{5}
$$
先取有界 $b$ 带的固定两向量。用 (3) 中的分离积分。把 $f_\alpha(L_D)$ 代成 $\sum_{y\in D}f_\alpha(l_y)$，对右边同样做。这一改变在格上的向量二次和中趋零，一致于位移。确实在每个共同谱点，先取有限多枚彼此不同的原子，格径足够小时它们各在不同格。删除其余原子时，两份读数在格上的绝对和误差均由剩余总质量乘固定的 Lipschitz 常数控制。对向量用有界带支配收敛，对 $\alpha$ 的支配只需原来的 $\min(1,x)$ 界及有界带。

位移平均使两枚原子落在同格的系数为 $(1-|y-y'|/h)_+$。此核是一个实偶概率密度 $h\,\mathrm{sinc}^2(hq/2)/(2\pi)$ 的 Fourier 变换，$\mathrm{sinc}(x)=\sin(x)/x$。严格验证算子夹项时，可把 $\mathbf1_{D}$ 的格标签和位移一起作辅助 Hilbert 空间，两原子对应的辅助向量内积就是该三角核。由 Gram 等距，换成上述概率空间上的 $e^{iq y}$ 给同一夹项。对每个谱点以 $\sum|f_\alpha(l_y)|\le C b$ 保证积分和强可测性，故不需为 $A$ 选择点态矩阵核。

写 $H_f(q)=\sum_{y\in J} e^{iq y} f(l_y)$，$H_1(q)$ 在下式特指 $f(x)=x$ 的情形。左端每个分离项由此化为
$$
              \langle\xi,H_{f_\alpha}(-q)A H_{g_\alpha}(q)\psi\rangle
$$
的频率平均。取 $s,t\le K$。对固定的分离参数，令 $\Phi_f(u)=f(x)/x$，$x=1/(2u)$，先在 $u\ge1/(2K)$ 定义，连续补到 $u=0$，无穷处取 $f'(0)$。可在 $u<1/(2K)$ 冻结 $x=K$。按[高频选择 (2)–(3)](../chart/odd.md)同一分位数证明，有
$$
          H_f(q)\xi-\Phi_f(a/q^2)H_1(q)\xi\ \longrightarrow\ 0 .
$$
也可在 $[0,K]$ 一致多项式逼近 $f(x)/x$ 后用奇次荷稿的 (2)，该项对任意整数次幂成立。且 $\|[\Phi_f(a/q^2),A]\|\to0$，由预解恒等式及一致逼近。故上式夹项与
$$
             \langle H_1(q)\xi,\,
                    A\,(\Phi_{f_\alpha}\Phi_{g_\alpha})(a/q^2)
                                         H_1(q)\psi\rangle
$$
之差趋零。对分离参数积分后，所乘的是 $R(x,x)/x^2=0$，包括连续端点。因上盖对频率与参数一致，概率密度的质量逃出任一有界 $q$ 区间，即得 (5)。
## 任意有限格组

先把 $I$ 分割为有限多个直径至多 $\delta$ 的大块 $J_i$，再在各块中用独立的 $\mathcal P_{h_i}(J_i)$。固定 $\delta$，依次将每个 $h_i$ 送零，最后送 $\delta$ 到零。以下若有误差项只取相继上极限。这一选择避免对多枚可比较的高频同时作选择。

在 (4) 固定 $n$，先看每个大块至多取一格的组。固定取哪些大块，再按上述顺序找第一个入选的块。此时其余入选大块中仍是固定的有限分割。把它们的分离项移到两端测试向量，仍在原来的 $b$ 带内，且对正要送零的网宽固定。因而 (5) 消去此项。对其余位移及分离参数的换序可用固定有限格数和有界带，或直接用 (4)。若先送零的全是未入选块，它们在这一项中不出现。

对某个大块中选择至少两格的组，(4) 中左侧的格平方和可另乘小量。具体其在共同谱点上的和由
$$
      C_{B,n}(1+s)^n\!
              \sum_{\substack{y,y'\in I\\0<|y-y'|\le\delta}} l_y l_{y'}
$$
上盖。选出同块的两枚不同格，对它们用 $\min(1,L_D)^2\le L_D$，对其余 $n-2$ 个求和即可。末和随 $\delta\downarrow0$ 逐点趋零，至多 $s^2$。故对固定向量支配收敛，右端仍用原界。由此所有 $n\ge1$ 的项逐个消失。$\delta$ 固定时 $V_\mathcal P$ 在 (2) 外侧的作用可换为 $V$，在所有 $h_i$ 充分小后误差趋零，(4) 给有界带间的一致算子范数。亦可在最后按最大格径 $\le\delta$ 一致换掉。阶数尾按 (4) 一致可和，遂在固定有界带间有
$$
               \mathbf E T_\mathcal P(A)
                                \ \rightharpoonup\ V A V^*          \tag{6}
$$
的相继极限。这里 (6) 的精确含义是对各矩阵元，差的模的相继上极限为零。格和位移平均可逐矩阵元作，有限分割的谱乘子随位移可测，因为对应的原子加权和是 Borel 积分。

## 去掉中间动量带

除 $[a,A]$ 有界及 $A\in\mathcal N$ 外，不需 $A$ 的高阶光滑性。在 $\mathcal N'$ 取任一 $C_0$，用 $b$ 的平移与支在负半轴内的紧支 Gevrey 核作卷积得 $C\in\mathcal N'$，阶数取 $1<\tau<2$。这样的 $C$ 强星稠密于有界球。可取在负半轴一段内由两端的 $\exp(-x^{-m})$ 反向拼乘并延零，$m>1$，阶数为 $1+1/m$。端点的 $j$ 次导数在半径 $c_m x$ 复盘上按 Cauchy 至多 $j!(c_m x)^{-j}\exp(-c'_m x^{-m})$，优化得所需界。

若 $\xi,\psi$ 在固定的 $b\le s$ 频带，则
$$
 \|\mathbf1_{b>L}C\psi\|+
      \|\mathbf1_{b>L} C^*\xi\|
           \le C_1(\|\psi\|+\|\xi\|)\exp(-c_1 L^{1/\tau}) .
$$
事实上将 $b^j$ 移过 $C$，第 $i$ 枚迭代对易子范数至多 $C_2^{i+1}(i!)^\tau$，故全部至多 $C_3^{j+1}(j!)^\tau$ 乘输入范数，取 $j$ 为小常数乘 $L^{1/\tau}$ 的整数部即可。对分带 $t\le b<2t$ 与固定 $s$ 带，(4) 求和的上盖仅为 $\exp(C_B\sqrt{2st})\|A\|$。因 $1/\tau>1/2$，可在 (6) 将一端换成 $C\psi$ 或 $C^*\xi$，逐二幂带去掉截断。每次有限分割本已给有界算子，不要求其无截断范数一致。

于是
$$
          \langle\xi,[V A V^*,C]\psi\rangle=0 .
$$
对上述 $C$、有界带向量用稠密性即有 $V A V^*\in\mathcal N$。可取 $a$ 的负向平移小卷积逼近任一 $A\in\mathcal N$，因为该方向使楔向内。最后按 $I\cap[-R,R]$ 穷尽，乘积酉强星收敛，得 (1)。

## 一对逼近实轴的零点

对固定 $\lambda>0$ 及 $t\ge0$，另有
$$
   \boxed{\quad
        U_{t,\lambda,I}=\exp\left(it\sum_{y\in I}
                          \frac{l_y}{\lambda^2-l_y^2}\right),
      \qquad U_{t,\lambda,I}\mathcal N U_{t,\lambda,I}^*
                                         \subset\mathcal N .
        \quad}                                                      \tag{7}
$$
确实对几乎所有共同谱点，没有 $l_y=\lambda$。先在 $b>0$ 的表示中用 $db/b$ 积分，对于固定 $\rho,Y$ 只有可数个禁值。大于 $\lambda/2$ 的原子只有有限个，小原子的绝对和可由 $C_\lambda b$ 控制。令
$$
           B_\epsilon(x)=
             \frac{(x-\lambda-i\epsilon)(x+\lambda-i\epsilon)}
                  {(x-\lambda+i\epsilon)(x+\lambda+i\epsilon)} .
$$
它满足本页条件。对 $x\ne\lambda$ 的正 $x$，取近一的对数有
$$
              \partial_\epsilon\log B_\epsilon(x)|_0
                            =4i x/(\lambda^2-x^2).
$$
在 $0\le x\le\lambda/2$ 上导数由 $C_\lambda x$ 一致上盖。因此取 $\epsilon=t/(4n)$ 得 $V_{B_\epsilon,I}^n\to U_{t,\lambda,I}$ 强星收敛。所列生成元可变号，未断言它是正生成元。它也没有推进一次权，此处无从只按正负拆开 (7)。上面的方法处理的是原子子测度，没有排除非原子部分或给出 C。
