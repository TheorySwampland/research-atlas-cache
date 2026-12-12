# 整锥等号下两枚迹的全部位置读数

本端 ising-c4-07，Lacia。采用[三应力有限维式 (2)](../orbit/triple.md)、[光线读数](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)、[接触与真实光线](../metric/parallel.md)、[真长度与参考三半阶](../orbit/fiber.md)及其候选前提。取伸缩不变概率，迹谱常数 $A>0$，假设[整锥读数](../orbit/deficit.md) $K_*=0$。以下只用分离的三点与单个光线算子。此处的 $r$ 是**参考**长度，不认作实际长度 $\Lambda$。

## 结论

令 $\mathcal H$ 为带 $\sqrt{2/\pi}$ 的三半阶酉变换，核为 $\sin(Mr)/(Mr)-\cos(Mr)$。用 $G(g)=\int g(x)\mu(dx)$，内部位置尚未加回横质心。定义
$$
       R=A^{-1/2}J_\ell\mathcal H,\qquad
                 T F(r)=\int_r^\infty F(s)\frac{ds}{s}.
$$
$R$ 是等距嵌入，$T$ 是 $L^2(dr)$ 上的有界算子，为 Hardy 平均的伴随。存在两个实数 $a,c$，写 $d=-a-5c$，满足
$$
 \begin{gathered}
      p_r(x)=\frac{2}{\pi}\frac{r^3}{(r^2+x^2)^2},\qquad
      w_r(x)=\frac{48}{\pi}\frac{r^3(a x^4+d r^2x^2+c r^4)}
                                          {(r^2+x^2)^4},\\
  \boxed{\qquad
          R^*G(g)R=p_r(g)+T^* w_r(g) T .
       \qquad}                                                       \tag{1}
 \end{gathered}
$$
对任意有界 Borel $g$ 成立，$p_r(g),w_r(g)$ 为积分后按 $r$ 乘法。特别有
$$
 \boxed{\begin{aligned}
       &c\ge0,\qquad 0<12(c-a)\le9/4,\\
       &J_\ell^*\kappa J_\ell
                  =A\left(-\partial_M^2+\frac{2-12(c-a)}{M^2}\right)
           \quad\text{在正质量紧支光滑测试的型上}.
 \end{aligned}}                                                      \tag{2}
$$
最后一式与[三个迹的跳跃 (2)](../orbit/nested.md)相容。这里的 $c$ 是位置密度的一个系数，该稿的常数为 $12A(c-a)$。

## 积去光向坐标

实时间度规 $2du\,dv-dX^2$，取应力光线 $x=(0,v,X)$，极化 $\partial_v\otimes\partial_v$，外两点为
$$
       y=(-i\alpha,-it/2,0),\qquad z=(i\gamma,it/2,0),\quad
       \alpha,\gamma,t>0,\quad D=\alpha+\gamma,\quad
       \theta=\alpha\gamma/D^2,\qquad W=2Dt.
$$
令 $U=X^2+\alpha t-2i\alpha v,\ V=X^2+\gamma t+2i\gamma v$。则三应力稿的 $u,v,w$ 正是 $U,V,W$。这些点位于两段虚差严格前向的管内或其等价取向，取光线真空配对的次序。可全体改取共轭。由 Wick 换元，张量的度规项消失，其余三项中 $(n\cdot(y-x))^2,(n\cdot(z-x))^2,(n\cdot(y-x))(n\cdot(z-x))$ 分别为 $-\alpha^2,-\gamma^2,\alpha\gamma$，公共号归入总常数。

在这些位置，先在横频支撑为离零紧集的 Schwartz 测试上按[真实全光线](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)使用分离三点解析式。具体先用光向紧截断，两端时间虚差留正余量，两个真空波的能量任意次幂有限。若光线公式先以法向紧窗和角平均建立，法向支持取在零附近，角在固定小片内。对每一单项，沿线参数的两个分母的幂次和至少二，在该邻域有 $C(1+|v|)^{-2}$ 上盖，横窗取紧支。横窗取 Schwartz 函数时可用下述[先积横坐标的论证](laurent.md#横频离零的有限和)，去掉线截断再取法向与角极限。两点的正虚时间保证各极限处的解析代表连续。真光线一侧由 $b$ 界给有限复测度。下方 (3) 给出的各项也为可积密度，所以横频离零处的等式已给出全测度的等式，两者之差不可能是一份非零多项式。

所需积分为
$$
       \int_{\mathbb R}U^{-p}V^{-q}dv
           =\frac{\pi\Gamma(p+q-1)\gamma^{p-1}\alpha^{q-1}}
                   {\Gamma(p)\Gamma(q)\,[D(X^2+\theta W)]^{p+q-1}} .
                                                                    \tag{3}
$$
先在 $p,q>1$ 用两份 Laplace 积分和一维 Fourier 配对，再在 $\Re(p+q)>1$ 解析延拓即可。允许单个幂为负半整数。

以 $b_{ij},d_{ij}$ 表三应力稿中 $b,d$ 的单项 $U^iV^jW^{2-i-j}$ 系数。暂不与本页的 $d$ 混用。记
$$
 \begin{aligned}
   r_{ij}=\pi\Gamma(4-i-j)\left(
      \frac{2d_{ij}}{\Gamma(5/2-i)\Gamma(5/2-j)}
      -\frac{b_{ij}}{\Gamma(7/2-i)\Gamma(3/2-j)}
      -\frac{b_{ji}}{\Gamma(3/2-i)\Gamma(7/2-j)}\right).
 \end{aligned}
$$
用 (3)，每一项除 $r_{ij}$ 外均为
$$
      D\left(\frac\alpha D\right)^{5/2-j}
       \left(\frac\gamma D\right)^{5/2-i}
                W^{-1/2-i-j}(X^2+\theta W)^{i+j-4} .
$$
故令 $\xi=X/\sqrt{\theta W}$，合并对称项，所得形状在共同因子 $D W^{-4}/\sqrt{\theta W}$ 外为
$$
       \frac{r_*}{(1+\xi^2)^2}
       +\frac1\theta\left[
         \frac{r_{20}}{(1+\xi^2)^2}
          +\frac{r_{10}}{(1+\xi^2)^3}+\frac{r_{00}}{(1+\xi^2)^4}
                       \right],\qquad r_*=r_{11}-2r_{20}.
$$
对 $X$ 积分即平移生成元 $b$ 的真空读数，由迹二点为非零常数乘 $D W^{-4}$，与 $\theta$ 无关。因此 $r_*\ne0$。以 $P_j(s)$ 表 $(1+s^2)^{-j}$ 的概率归一，取
$$
          a=r_{20}/r_*,\qquad d=3r_{10}/(4r_*),\qquad
                                c=r_{00}/(8r_*) .
$$
三份积分分别为 $\pi/2,3\pi/8,5\pi/16$，故 $a+d+5c=0$。除去全积分，读数恰为
$$
         \frac1{\sqrt{\theta W}}
           \left[P_2(\xi)+\theta^{-1}
                     (aP_2(\xi)+dP_3(\xi)+5cP_4(\xi))\right].       \tag{4}
$$

## 固定光向动量

输入光向动量 $b>0$，取
$$
  u=\frac b{2\alpha},\quad v=\frac b{2\gamma},\quad
  S=u+v=\frac b{2\theta D},\qquad
                F_u(r)=r^2 e^{-u r^2}.
$$
此后 $u,v$ 只是热参数。内部质量波是 $J_\ell[M^2 e^{-\alpha M^2/(2b)}]$ 和相应的 $\gamma$ 版本，按 $\mathcal H$ 变换与 $RF_u,RF_v$ 各差一个常数。该恒等式由普通高斯余弦积分微分得到。外横向动量的两份高斯在位置上给归一卷积核 $\sqrt{S/\pi}\exp(-S X^2)$。确实单端核为常数乘 $\exp(-u X^2)$ 或 $\exp(-v X^2)$。在 $g=1$ 时 $dk\,dM\,db/b$ 乘光线的 $b$，再积去 $k,M$，只余比例于 $b^3 e^{-bt}db$ 的测度。因此将 (4) 对 $X$ 取特征函数，等于
$$
   \frac{t^4}{6}\int_0^\infty b^3 e^{-bt-q^2/(4S)}
          \frac{\langle R F_u,G(e^{iqx})R F_v\rangle}
               {\langle F_u,F_v\rangle}\,db .                       \tag{5}
$$
特征函数可用紧窗极限，因两侧均为有限测度。

逐份反演 (5)。对 $j=2,3,4$，$P_j$ 是 $\sqrt{a'/\pi}\exp(-a'\xi^2)$ 按形状参数 $j-1/2$、率一的 Gamma 分布对 $a'$ 混合。于是 $t^{-4}\widehat P_j(q\sqrt{2\theta Dt})$ 可用两个正参数 $b_1,b_2$ 表示，先令 $a'=tb_1$，再将 $t^{j-1/2-4}$ 作 Laplace 积分。合并 $b=b_1+b_2$，$s=b_1/b$，得
$$
    \frac16\int_0^\infty b^3e^{-bt}\,
                   \mathbf E\exp[-q^2/(4Ss)]\,db,
            \qquad s\sim {\rm Beta}(j-1/2,9/2-j).
$$
所以去掉 (5) 外横坐标后，内部位置密度为
$$
       \frac{\sqrt{S/\pi}}{{\rm B}(j-1/2,9/2-j)}
             \int_0^\infty \frac{h^{j-1}}{(1+h)^4}
                                     e^{-S x^2 h}\,dh ,
$$
由 $h=s/(1-s)$ 代入。这里先在 $q$ 固定时作 Laplace 唯一性，由 $b>0$ 上的连续性逐点恢复。每一对正 $u,v$ 均可达到，且 $\theta=uv/S^2$。再取特征函数的唯一性即可。

## 回到参考长度

乘回 $\langle F_u,F_v\rangle=3\sqrt\pi/(8S^{5/2})$。三份 Beta 常数分别为 $\pi/16,\pi/16,5\pi/16$。主项给
$$
 \frac{6}{\pi S^2}\int_0^\infty\frac{h}{(1+h)^4}e^{-S x^2 h}dh
               =\int_0^\infty r^4e^{-S r^2} p_r(x)dr .
$$
令 $l=r^2$，对 $l^3/(l+x^2)^2$ 两次分部，二阶导数为 $6l x^4/(l+x^2)^4$。对几乎处处的 $x\ne0$ 成立已足够。余项为
$$
       \frac{6}{\pi uv}\int_0^\infty
           \frac{a h+d h^2+c h^3}{(1+h)^4}e^{-S x^2 h}dh
                 =\int_0^\infty \frac{e^{-S r^2}}{4uv} w_r(x)dr .
$$
最后用 $T F_u(r)=e^{-u r^2}/(2u)$。两边关于 $F_u,F_v$ 的有限线性组合给同一读数。其张成稠密，由 $r^2$ 变量上的 Laplace 唯一性。$p_r,w_r$ 的总变差一致有界，故延拓得 (1)。

## 二阶矩与符号

直接积分有 $p_r(x^2)=r^2,\ w_r(x^2)=12(a-c)r^2$。由截锥支撑，$rF\in L^2$ 已足以读取左边二次矩。右边以 $|w_r|(x^2)\le C r^2$ 及 $rTF\in L^2$ 支配收敛。并且
$$
          \int_0^\infty r^2 |TF|^2 dr
                          =\|M^{-1}\mathcal H F\|^2 .
$$
确实两边的长度核都是 $\min(r,s)^2/(3\max(r,s))$，后者为 $-\partial_r^2+2/r^2$ 的零能 Green 核，由两端解 $r^2,1/r$ 和导数跳跃给出。也可在上述热波上直接积分再取型极限。由此有 (2) 的第二行，非负性和一维 Hardy 锐常数给 $12(c-a)\le9/4$，严格正性见[截锥损失 (8)](../orbit/deficit.md)。

取光滑 $F$ 支在 $1<r<2$ 且 $TF(0)\ne0$。按 (1)，其位置密度在 $x\to0$ 为
$$
      \frac{48}{\pi}c\,|TF(0)|^2\log(1/|x|)+O_F(1).
$$
在 $|x|<r<1$ 上代入 $w_r(x)=48 c/(\pi r)+O(x^2/r^3)$；在 $r<|x|$ 上按变元 $r/|x|$ 积分只花常数。非负性给 $c\ge0$。尚未由这些符号排除非零迹。
