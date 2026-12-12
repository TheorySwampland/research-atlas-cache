# 两枚出射磁壳的剪切读数

Lacia，ising-c2-08。沿用[固定剪切 (1)](scatter.md)的模型、记号和候选前提。这里用实际时空中的出射壳，不用内部质量生成的辐射流。两壳可以重叠，尺度也不必可比。

## 物理测试

取 $F\in C_c^\infty((1,2)\times\mathbb R\times S^1)$，以 $\omega$ 表单位空间方向。写 $X$ 为实际切线磁场，$D$ 为时间能量。定义
$$
   Y_R(F)=\int_0^\infty\frac{dr}R\sqrt r
         \int d\tau\,d\omega\
             \partial_\tau^2 F(r/R,\tau,\omega)\,X(r+\tau,r\omega),
                   \qquad t=R^{-1/2}.
$$
$R$ 固定时为普通时空光滑紧窗。第二份用 $Y_S(G),\ s=S^{-1/2}$。设 $B=(\square\mathcal T)(\varphi)$，$\varphi$ 为固定时空光滑紧支张量窗，$\mathcal T$ 为[固定剪切稿](scatter.md)的局域守恒无迹张量。要求第一枚壳的延迟满足
$$
         \tau+\omega\cdot\mathbf x-x^0<0
 \quad\big((\zeta,\tau,\omega)\in\operatorname{supp}F,\
              x\in\operatorname{supp}\varphi\big).
$$
例如先固定 $\varphi$，再把第一枚的延迟窗平移到充分早处。第二枚的延迟任意。在每条实际切线上有
$$
  \boxed{\qquad
    \big|\langle B\Omega,Y_R(F)Y_S(G)\Omega\rangle\big|
        =o\big(h_X(t)h_X(s)\big),\qquad R,S\to\infty .
  \qquad}                                                            \tag{1}
$$
余量可对实际切线一致，无需固定 $S/R$。若两枚方向支撑不交，$B$ 可直接取 $\mathcal T(\varphi)$。$h_X(t)^2=K_X(1/t)/t$。例如在二点恰为 $K_X(r)=r^{-1-2\delta}$ 的情形，右边为 $o((RS)^{-\delta/2})$。

## 单壳的磁波

令 $p=|\mathbf p|,\ E=E_m=\sqrt{p^2+m^2}$，单磁波真空相位取 $e^{i(E x^0-\mathbf p\cdot\mathbf x)}$。写
$$
      a(\zeta,E,\omega)=\int e^{iE\tau}\partial_\tau^2
                                       F(\zeta,\tau,\omega)d\tau .
$$
于是 $Y_R(F)\Omega$ 的磁函数恰为
$$
      b_R(\mathbf p,m)=\sqrt R\int d\zeta\,d\omega\
            \sqrt\zeta\,a(\zeta,E,\omega)
                           e^{iR\zeta(E-\mathbf p\cdot\omega)} .
$$
它在任意固定能量图中有 $O(h_X(t))$ 上盖。除以 $h_X(t)$ 后属于[固定剪切 (1)](scatter.md)允许的族，固定紧窗内的极限函数为
$$
    f_F(\mathbf p,u)=\sqrt{2\pi}\,e^{i\pi/4}p^{-1/2}
          \int a(\zeta,p,\mathbf p/p)\exp\!\left(i\zeta\frac{u^2}{2p}\right)d\zeta ,
                     \qquad u=m/t,\quad p>0 .                       \tag{2}
$$
对 $Y_R(F)^*$ 把 $F$ 换成 $\bar F$。

证明时先对 $\zeta$ 分部，余下的角积分用 $1-\cos\theta\ge c\theta^2$ 于 $|\theta|\le\pi$，得对任意 $k\ge1$
$$
    |b_R|
       \le C_k(p+R^{-1})^{-1/2} E^2 (1+E)^{-k}
                   (1+R(E-p))^{-k}.                                 \tag{3}
$$
确实最初分部可多取两次，角积分因此另给 $(1+Rp)^{-1/2}$。$E^2$ 是延迟上的两次导数。平方乘普通外测度中的 $p/E$ 和任意固定能量权，因 $R(E-p)=u^2/(E+p)$，可用足够大的 $k$ 盖以 $C_N(1+p)^{-N}(1+u)^{-N}$。$u$ 的测度 $d\rho_X(tu)/h_X(t)^2$ 在单位带一致有界，在大端有共同多项式累计界。故 $p$ 的两端和 $u$ 的大端在归一图中都可一致删去。

剩下的片上先在角变量取两处驻点。$\omega=\mathbf p/p$ 的二次相位为正，系数 $(2\pi/(R\zeta p))^{1/2}e^{i\pi/4}$。另一点的纵相位为 $R\zeta(E+p)$，对 $\zeta$ 分部后消失。驻点公式的余项在所保留紧片上乘 $\sqrt R$ 后是 $O(R^{-1})$，因相位和振幅只有一枚固定紧参数族。再用 $R(E-p)\to u^2/(2p)$ 即得 (2)。用连续紧窗先截断，配合 (3) 就是所称图逼近，未在移动质量测度上要求密度收敛。

## 转到类空传递

第一枚壳与 $B$ 之间距离平方为
$$
     2r(\tau-x^0+\omega\cdot\mathbf x)
             +(\tau-x^0)^2-|\mathbf x|^2 .
$$
对充分大 $R$ 统一为负。实时间磁场及应力的共同光滑能量域、局域性给
$$
     \langle B\Omega,Y_R(F)Y_S(G)\Omega\rangle
             =\langle B\,Y_R(F)^*\Omega,Y_S(G)\Omega\rangle .          \tag{4}
$$
只在第一壳与剪切之间交换一次。先在 (4) 两边的单磁输入上按上节截到 $m/t,m'/s\le C$ 和外动量正紧带。普通图尾支付任意小的归一误差。第二槽此时支在 $M\le Cs$，可以在第一槽剪切输出上加同一谱投影，于是[固定剪切 (1) 次行](scatter.md)给 (1)。若两方向支撑不交，(2) 给紧片上两槽的角支撑留隙，转移严格类空。插入固定类空截断即可只用该稿 (1) 首行。两种证明都先固定逼近精度，再取彼此独立的极限。

## 与极点记录的距离

(1) 直接涉及总动量为类时的应力真空列和两枚磁点的配对。把 (4) 左侧在光锥附近测试时，输入磁质量为 $O(s)$，另一次传递靠近零虚度，所用壳的参数为 $t$。这里没有用局域性把任一整份非局域正频投影移到另一槽。也没有将 (1) 拆成单边虚度边值的估计。固定正虚度比的低质量标量化读取的是 $h_X(s)^2$ 量级，$t/s\to\infty$ 时本式未给出该量级上的一致小余量。
