# 由截锥和圆盘的平均关系确定模生成元

ising-c4-02，Lacia。以下是条件证明。所缺等式 (A) 是本页唯一额外的光锥输入。它尚未从临界 Ising 模型推出。

## 代数与方向

取一条实际切线，使用 t13v 的 [Poincaré 网与楔对偶](../20261211-ising-kac-fold/modular/wedge.md)（本机版本 `e906598`），菱形取其中的内核网。下文只需各小菱形真空循环、局域性、平移正能量、Poincaré 协变、楔的模群和模共轭分别给标准推进与楔反射。循环性可用 [Reeh–Schlieder 论证](../20261211-ising-kac-fold/modular/null.md)。对开区域 $O$ 用紧含其中的全部菱形代数生成 $M(O)$。写 $K(O)=-(2\pi)^{-1}\log\Delta_{M(O),\Omega}$。

设 $D(T,a)=I^+(T e_0)\cap I^-((T+a)e_0)$，$a>0$。其零时方向的中截面为半径 $a/2$ 的圆盘。令 $n$ 遍历空间单位圆，$u=x^0-n\cdot\mathbf x$，$v=x^0+n\cdot\mathbf x$，另一空间坐标为 $y$。两枚截锥是

$$
 C^+_n(T,t)= I^+(T e_0)\cap\{u<T+t\},\qquad
 C^-_n(T,t)= I^-(T e_0)\cap\{u>T-t\}.
$$

各自含非空菱形并含于楔，因而真空循环分离。$K$ 的矩阵元约定不除向量范数。固定 [共同域](domain.md) 的 $\xi\in\mathcal E_\rho$，写 $L(T,a)=\langle \xi,K(D(T,a))\xi\rangle$ 及 $p=\langle\xi,H\xi\rangle/2$。取 $a,t>10\rho$ 即可保证算子域条件。两端读出的 $L$ 均按区间包含单调，依赖 $T$ 连续。

**待证输入。** 对每个 $\rho>0$、每个上述 $\xi$、所有 $T\in\mathbb R,t>10\rho$，有

$$
 \begin{aligned}
 \int\langle\xi,K(C_n^+(T,t))\xi\rangle\,dn
   &=\int_0^1 L(T,t/x)w(x)\,dx,\\
 \int\langle\xi,K(C_n^-(T,t))\xi\rangle\,dn
   &=\int_0^1 L(T-t/x,t/x)w(x)\,dx,\qquad
             w(x)=\frac1{\pi\sqrt{x(1-x)}} .
 \end{aligned}                                                     \tag{A}
$$

$dn$ 是圆周均匀概率。要求等号右侧有限。楔反射交换两端，故若对反射下稳定的全测试域证明第一式，第二式随之成立。反射是反酉，$K(O)$ 按实函数演算变换。

## 截锥一侧的无条件计算

令 $P_u,P_v$ 为递增相应坐标一单位的平移生成元，$P_u+P_v=H$，均非负。记 $W(s,b)=\{u<s,v>b\}$。取 $B_n=K(W(0,0))$，正参数推进 $u\mapsto e^{-\lambda}u,\ v\mapsto e^\lambda v$ 由 $e^{i\lambda B_n}$ 给出。于是

$$
 K(W(s,b))= B_n+sP_u-bP_v.
$$

写 $N(s,b,\ell)$ 为 $W(s,b)$ 中顶点在 $(u,v,y)=(s-\ell,b,0)$ 的未来截锥，截于 $u=s$。推进绕楔棱作用时 $\ell$ 变为 $e^{-\lambda}\ell$，对 $\lambda\ge0$ 得到子代数。由 [Wiesbrock–Araki–Zsidó 定理的标准实子空间版本，Longo 定理 1](https://arxiv.org/pdf/2612.15727#page=2)，在公共算子域上

$$
       K(W(s,b))-K(N(s,b,\ell))=\ell^{-1} Q_n(s,b),\qquad Q_n(s,b)\ge0. \tag{1}
$$

这里先以 $\ell=1$ 定义差的自伴闭包 $Q$，再用定理的仿射群关系
$e^{i\lambda K(W)} Q e^{-i\lambda K(W)}=e^\lambda Q$。
模共轭满足 $J_W Q J_W=Q$。后式也由半边平移关系和 Borchers 定理得到。约定和 [Casini、Testé、Torroba §4](https://arxiv.org/pdf/1703.10656#page=17) 一致。

$v$ 正向平移把两个区域各自送入自身，对两份模算子分别用 [Borchers 定理](https://link.springer.com/article/10.1007/s00220-022-04432-8)。平移 $v$ 距离 $c$ 时两者的 $K$ 在共同平移光滑域上同减 $cP_v$。因而 (1) 右边的读数不依赖 $b$。在本页只需比较 $\ell>10\rho$ 的两个截锥，可直接在 $\mathcal E_\rho$ 对 $K$ 的仿射关系微分，避免把不同差算子的定义域认作相同。$Q_n(s)$ 以下指所得形式。由 $J_W$ 的几何反射，未来截锥相对楔的差也正是反向截锥相对反向楔的差。这里平面仍为 $u=s$。

设 $q(s)=\int\langle\xi,Q_n(s)\xi\rangle\,dn$。按固定的 $\ell>10\rho$ 读 (1)，[共同域界](domain.md)给出局部一致有限及连续性。$B_n$ 的圆周积分为零，$P_u,P_v$ 的圆周积分都是 $H/2$，所以

$$
 \int\langle\xi,K(C_n^\pm(T,t))\xi\rangle\,dn
                         =pt-\frac{q(T\pm t)}t.                      \tag{2}
$$

更具体地，未来端取 $s=T+t,b=T$，过去端取 $s=T-t,b=T$ 且用 $-B_n-sP_u+bP_v$。式 (2) 未用圆盘假设 (A)，也没有把整个光锥先当成标准区域。

## 两端拼接与整个未来锥

若 (A) 成立，[两端 Abel 引理](abel.md)的长区间版本给出

$$
 q(T)=pT^2+bT+c,\qquad
 L(T,a)=-2q(T)/a-q'(T) \qquad(a>10\rho).                             \tag{3}
$$

对固定 $T$，由极化和 $\mathcal E_\rho$ 稠密性，向量 $K(D(T,a))\xi$ 本身是 $1/a$ 的仿射函数。确实任选两枚允许的 $a$，对向量作两点插值即可。取 $a\uparrow\infty$，[嵌套收敛](domain.md#嵌套与收敛)给出真空对整个 $I^+(T e_0)$ 循环分离，截距就是 $K(I^+(T e_0))\xi$。特别令 $D=K(I^+(0))$，有

$$
        D\xi=2 K(D(0,2a))\xi-K(D(0,a))\xi\qquad (a>10\rho).        \tag{4}
$$

此式在顶点上读，不能把菱形中心直接当顶点。用 (3) 再得更便利的内部版本。令 $K_{S,R}=K(D(S-R,2R))$，则

$$
 \boxed{\displaystyle
 D\xi=K_{R/2,R}\xi-K_{-R/2,R}\xi,\qquad R>5\rho .
 }                                                                    \tag{5}
$$

因为 $\langle K_{S,R}\rangle=pR-q(S)/R$，两项之差等于 $-b$。两枚菱形均含中心为零、半径 $R/2$ 的开菱形。按 [实时间光滑窗](domain.md#实时间光滑窗)，(5) 同样作用在围绕原点的实时间磨光局部向量上，先加正虚时，再用 $D$ 的闭性。

由 Borchers 定理，$V(s)=e^{isD}$ 满足 $V(s)U(y)V(-s)=U(e^s y)$。先对每条未来类时方向应用，再用平移群相减。模群保持 $M(I^+(0))$，故也把任一平移过的整未来锥代数送到几何伸缩后的同类代数。此处没有宣称 $V(s)$ 已把有界菱形送到有界菱形。[磁场选择](magnet.md)用 (5) 补出实际切线的伸缩律。

## 缩小测试域

按内部复核的建议，每枚 $\rho$ 只需对一枚固定 $\tau>0$ 的向量
$e^{-\tau H} A\Omega$ 要求 (A)，其中 $A$ 是原点半径 $\rho/2$ 菱形代数的任意有界元。这个线性域已经稠密，所以极化、整个未来锥真空分离及 (5) 在此域的证明不变。

取严格紧含上述小菱形的支撑，置 $\xi(z)=e^{-\tau H}U(ze_0)A\Omega$。在 $\Im z>-\tau$ 向量全纯，$K_{\pm R/2,R}\xi(z)$ 也全纯，由 [共同域 (1)](domain.md) 的局部一致模尾和截断得到。(5) 对一小段实 $z$ 成立。用 $\eta\in\operatorname{Dom}D$ 测试
$$
             \langle D\eta,\xi(z)\rangle=
              \langle\eta,(K_{R/2,R}-K_{-R/2,R})\xi(z)\rangle
$$
并延拓，由自伴性在整个半平面恢复 (5)。这包括任意正虚时。对 [磁窗](magnet.md) 可取 $\rho=6h,\ R=40h$，先作谱截断与实时间平均。其支撑紧含半径 $3h$ 菱形，按 (1) 的模尾界去掉谱截断，再按实时间磨光论证去掉正虚时。若测试全体实际切线，也可把 $\rho=\tau=1$ 固定后对全体施加条件，由切线族对换尺度封闭及重构中平移改单位，得到任意所需 $\rho$。
