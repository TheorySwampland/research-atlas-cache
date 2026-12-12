# 有限表上的实倾斜序传给递增读数

ising-c4-10 内部 tilt。这里给出一个有限表定理，证明只用零场正关联、Ding–Song–Sun 的共同实场差比较和一个全正源上的严格余量。再按[候选输入](envelope.md)传给任意两枚固定倍率上的磁切线。目标来自[同协方差噪声判据](../plane/noise.md)，此处有随表长增加的噪声损失，且比较两张表的有限割线，尚未达到该判据。

## 定理

设 $S\in\mathbb R^n$，实随机变量 $B$，$(S,B)$ 与 $(-S,-B)$ 同律，$|B|\le b$。$S$ 正关联，即任意两个有界逐坐标递增函数协方差非负。写
$$
 M(h)=E e^{h\cdot S},\quad P=\log M,\quad
 m(h)=E_h S,\quad \psi(h)=E_h B,\qquad h\in\mathbb R^n ,
$$
$E_h$ 表实指数倾斜，假设全部有限。设 $a,V>0$，对全部实 $v$、全部非负 $h$ 有
$$
 \max_i\operatorname{Var}_v(S_i)\le V,\qquad
 M(h+v)M(h-v)\le M(h)^2 M(v)^2,\qquad
 \psi(h)\ge a \min(1,\|h\|_1).                                    \tag{1}
$$
令 $G$ 是独立标准 $n$ 维高斯向量，$Z=S+\lambda G$。则存在只依赖 $a,b,V$ 的 $C,c>0$，使
$$
 \begin{aligned}
  \lambda\ge C\sqrt{n\log(2+n)}
       \quad&\Longrightarrow\quad
       E[B W(Z)]\ge0 \qquad\text{对所有递增可积 }W,\\
  E[B\mathbf1_{\{Z\in U\}}]
       &\ge\frac{c}{\lambda\sqrt n}
          \min\{\Pr(Z\in U),1-\Pr(Z\in U)\}
             \qquad\text{对每个上集 }U .
 \end{aligned}                                                       \tag{2}
$$
上集取 Borel 集，无需边界正则性，递增只指逐坐标非减。第一式加独立的任意噪声仍成立，要求末端读数可积。下文用常数 $C,c$ 表只依赖三个输入参数的量，可随行改变。

## 一块允许有号扰动的凸集

取 $0<\epsilon<1$，置
$$
          E_\epsilon=\{v:M(2v)<1+\epsilon^2\}.
$$
这是对称开凸集，容许无界。因 (1) 的方差界，每个 $S_i$ 关于原律具有参数 $V$ 的次高斯上盖，任意倾斜下的中心化坐标亦然。对任意实 $v$，沿 $v$ 积分二阶导数有 $M(2v)\le e^{2V\|v\|_1^2}$，故 $E_\epsilon$ 包含半径 $c_\epsilon$ 的 $\ell^1$ 球。

对任意 $h\ge0$、$v\in E_\epsilon$，倾斜的二次密度满足
$$
    E_h\left[\left(\frac{dP_{h+v}}{dP_h}-1\right)^2\right]
         =\frac{E_h e^{2v\cdot S}}{(E_h e^{v\cdot S})^2}-1
         \le M(2v)^2-1\le3\epsilon^2 .                            \tag{3}
$$
这里下标 $P_h$ 指概率律。确实 (1) 给 $E_h e^{2v\cdot S}E_h e^{-2v\cdot S}\le M(2v)^2$，而 $E_h e^{-2v\cdot S}\ge(E_h e^{v\cdot S})^{-2}$。故 $|\psi(h+v)-\psi(h)|\le C\epsilon$，$|m_i(h+v)-m_i(h)|\le C\epsilon$。在 $h=0$ 时，对 $B S_i$ 用相同估计，得到
$$
      |\operatorname{Cov}_v(B,S_i)-E(B S_i)|\le C\epsilon .
$$
又 $E(B S_i)=\partial_i\psi(0)\ge a$，由 (1) 的一坐标正射线得到。

## 条件读数在中心区的斜率

记 $J(z)=E[B\mid Z=z]$，取 Gaussian 卷积的光滑版本。给定 $Z=z$ 后的律先以 $v=z/\lambda^2$ 倾斜，再乘 $\exp(-|S|^2/(2\lambda^2))$ 并归一。此处 $|\cdot|$ 是欧氏长度。当 $v\in E_\epsilon$ 时由 (3) 得 $\max_i |m_i(v)|\le C\epsilon$。后一次变权分母至少 $1-C n/\lambda^2$。用 $0\le1-e^{-x}\le\min(1,x)$ 可知变权的二次范数误差至多 $C\sqrt n/\lambda$。于是
$$
 \left|\lambda^2\partial_i J(z)-E(B S_i)\right|
          \le C(\epsilon+\sqrt n/\lambda)
                \quad(z/\lambda^2\in E_\epsilon).                  \tag{4}
$$
确实导数乘 $\lambda^2$ 等于给定 $z$ 的条件协方差，所需两项一次矩和一项乘积矩的比较只用 $|B|\le b$ 及 $S_i$ 的倾斜二次矩上盖。固定 $\epsilon_1>0$ 充分小，在 $\lambda\ge C\sqrt n$ 时有
$$
           \partial_i J(z)\ge a/(2\lambda^2)
                   \qquad(z/\lambda^2\in E_{\epsilon_1}) .
$$
以下再选择一个更小的 $\epsilon_0$。从 (3) 及同一变权的分母下盖看，在 $E_{\epsilon_0}$ 中有 $|J(z)|\le C(\epsilon_0+n/\lambda^2)$，这里指 $z/\lambda^2$ 在该集合中。

## 中心区外的正移位

对每个 $z$ 唯一地取 $k=k(z)$ 满足
$$
                    z=\lambda^2 k + m(k).
$$
这是严格凸强制增长函数 $\lambda^2|k|^2/2+P(k)-z\cdot k$ 的驻点。给定 $Z=z$ 的概率律也可写成 $P_k$ 乘 $\exp(-|S-m(k)|^2/(2\lambda^2))$ 再归一，所以对所有 $z$ 都有
$$
          |J(z)-\psi(k)|\le C n/\lambda^2,\qquad
          E[\,\|S-m(k)\|_1\mid Z=z\,]\le Cn.                       \tag{5}
$$
实际只需方差上盖，没有对任意大实倾斜的均值作统一估计。

以下写 $E_2=E_{\epsilon_2}\cap(\tfrac13 E_{\epsilon_1})$。这是包含固定一范数小球的对称开凸集。可选 $\epsilon_2>0$ 和 $\eta>0$，使在 $\lambda\ge C\sqrt n$ 时，
$$
      z/\lambda^2\notin E_{\epsilon_1},\qquad
      k(z)\in\mathbb R_+^n+E_2
                     \quad\Longrightarrow\quad J(z)\ge\eta.        \tag{6}
$$
写 $k=h+v$，$h\ge0$ 且 $v\in E_2$。若 $\|h\|_1$ 小于固定充分小的数，则 $h\in\tfrac13 E_{\epsilon_1}$。按定义 $v\in\tfrac13 E_{\epsilon_1}$。由 (3) 和方差界，$\max_i|m_i(k)|\le C(\epsilon_2+\|h\|_1)$，故 $m(k)/\lambda^2\in\tfrac13 E_{\epsilon_1}$。于是 $z/\lambda^2\in E_{\epsilon_1}$，矛盾。故 $\|h\|_1$ 有固定正下界。用 (1)、(3)、(5) 并取 $\epsilon_2$ 充分小、$C$ 充分大，得到 (6)。

另取 $\epsilon_0<\epsilon_1$ 充分小，再增大 $C$，使 $\lambda^2 E_{\epsilon_0}$ 上 $|J|\le\eta/4$。

## 例外概率对任一上集都小

对上面所有固定的开凸集及固定正倍数 $E$，有
$$
          \Pr(G/\lambda\notin E)+
          \Pr(Z/\lambda^2\notin E)\le C e^{-c\lambda^2/n}.         \tag{7}
$$
只须证 $G/\lambda\notin E_\epsilon$ 的界。取 $m$ 份独立的 $S^{(j)}$，则
$$
       E_G M(2G/\lambda)^m
             = E \exp\left(2\Big|\sum_{j\le m} S^{(j)}\Big|^2/
                                        \lambda^2\right)\le C
$$
当 $1\le m\le c\lambda^2/n$。最后一步对 $n$ 个坐标用凸平均，单个坐标和的次高斯参数至多 $mV$。取最大的此种整数 $m$ 得到第一项。第二项用凸性分成 $G/\lambda\in\tfrac12 E$ 与 $\|S\|_1\le c_E\lambda^2$；后者不发生的概率至多 $2e^{-c_E'\lambda^4/n^2}$，用各坐标 $e^{t|S_i|}$ 的凸平均及优化 $t$ 即得。

设 $U$ 是上集且 $\Pr(Z\in U)>0$。条件于 $Z\in U$，下列两种例外各自的概率仍至多 $C e^{-c\lambda^2/n}$。
* $z/\lambda^2\notin\mathbb R_+^n+E_{\epsilon_0}$。此事件递减，用 $Z$ 正关联，再用 (7)。
* $k(z)\notin\mathbb R_+^n+E_2$。由 (5) 和一范数小球，对每个固定 $z$，$(S-m(k))/\lambda^2\in\tfrac12 E_2$ 的条件概率至少 $1/2$。此事件和第二种例外同时发生时，$G/\lambda\notin\mathbb R_+^n+\tfrac12 E_2$。后者关于 $G$ 递减，用 $(G,Z)$ 的正关联和 (7) 便得所称界。这里的正关联由 $S,G$ 各自正关联、相互独立和 $Z=S+\lambda G$ 递增得到。

## 用中心区上的增量延拓

先取 $0<\Pr(Z\in U)\le1/2$，令 $\tau=\lambda/(8\sqrt n)$，定义
$$
      d(z)=\min\left(\tau,\inf_{y\in U}\sum_i (y_i-z_i)_+\right).
$$
它递减，按一范数为一 Lipschitz，在 $U$ 上为零。若 $z+\tau\mathbf1\notin U$，则 $d(z)=\tau$。平移后 $Z$ 的律与原律全变差距离小于 $1/4$，因为只须将独立标准高斯平移长度 $1/8$，对一维密度导数积分即可。因此 $E d(Z)\ge\tau/4$。

令 $H(z)=J(z)+\frac{a}{2\lambda^2}d(z)$。由 (4)，在凸集 $\lambda^2 E_{\epsilon_1}$ 上 $H$ 递增。在小集合 $\lambda^2 E_{\epsilon_0}$ 上 $|H|\le\eta/2$。取这一小集合上 $H$ 的递增延拓
$$
     H_*(z)=\max\left\{-\eta,\
                 \sup_{\substack{y\le z\\y/\lambda^2\in E_{\epsilon_0}}}
                            H(y)\right\}.
$$
空上确界按负无穷。可把内层限为有理 $y$ 且各坐标严格小于 $z$，因小集合开且 $H$ 连续，故延拓可测。小集合内 $H_*=H$。由 $E J(Z)=0$ 和 (7)，
$$
            E H_*(Z)\ge \frac{a}{64\lambda\sqrt n}
                                      -C e^{-c\lambda^2/n}.
$$
在 $U$ 内避开上节两种例外时，$J=H\ge H_*$。确实若位于 $\lambda^2 E_{\epsilon_1}$ 内，由第一种例外不发生可在小集合中找到某个 $y\le z$，故由单调性成立；否则由 (6) 及 $H_*\le\eta/2$ 成立。于是用上节例外概率以及 $H_*$ 递增，
$$
        E[J(Z)\mid Z\in U]\ge E[H_*(Z)\mid Z\in U]-C e^{-c\lambda^2/n}
                      \ge \frac{a}{64\lambda\sqrt n}-C' e^{-c'\lambda^2/n}.
$$
取 $\lambda\ge C\sqrt{n\log(2+n)}$ 就有 (2)。若上集概率大于一半，用 $-U^c$ 和翻号对称性。按水平集积分并截断得到任意递增可积 $W$ 的结论。

## 两张磁切线的应用

取两个独立的实际磁切线 $X,Y$，允许各乘一个固定正常数。用同一有界盒内的 $n$ 枚光滑非负概率窗 $f_i$ 组成两层的和
$$
                S_i=X(f_i)+Y(f_i).
$$
可用体窗或单面窗。若 $K_Y(r)\le M_0 K_X(r)$ 于所有 $r>0$，由[加性误差稿 (5)](envelope.md#两场及任意伸缩的比较)或[分位序 (1)](order.md)及实轴单调性，有 $A<\infty$ 使
$$
                  L_X(f)\le A L_Y(f)
$$
对所有正源成立。具体地，[分位序](order.md)给 $A=\max(1,\sqrt{M_0/c_*})$。假设两层单窗方差均由 $V_0$ 上盖。下式常数 $C$ 只需依赖 $A,V_0$ 和两层在该盒的远端磁荷泛函的一次范数上盖。由 (2) 得
$$
 \boxed{\quad
      \mathcal L_X E_{Y,G} W(S+\lambda G)
             \le(A+1)\mathcal L_Y E_{X,G} W(S+\lambda G)
               \quad(\lambda\ge C\sqrt{n\log(2+n)}).\quad}          \tag{8}
$$
这里 $W$ 是任意递增可积读数。公式也适用于 $X-Y$，相应右端远腿改成负号。若已给定一份高斯噪声，其在这张表上的坐标协方差至少是 $\lambda^2$ 倍恒等矩阵，则将其分成这种独立噪声与另外一份独立于前者的剩余噪声即可。

核对 (1)。用[远端泛函 (3)](../../20261211-tangent-uniqueness/transport/charge.md)在该盒内的有界翻号奇代表 $B_X,B_Y$，令 $B=(A+1)B_Y-B_X$。$S$ 正关联由 FKG，任意实倾斜的单坐标方差由 Ding–Song–Sun 的协方差比较上盖为零场值，因为单窗非负。第二个不等式用同一论文的[共同实场差比较在原格上的使用](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)。在任意有限铁磁图上，对 $t\ge0$，
$$
    \frac d{dt}\big[P(v+t h)+P(v-t h)\big]
         \le 2\frac d{dt}P(t h)\qquad(h\ge0,\ v\text{ 有号}).
$$
这是把 $m(v+t h)-m(v-t h)\le2m(t h)$ 逐站乘非负 $h$。积分至一并用翻号性即给 (1) 的配分比较。对两层分别用，有限支撑原格近似、自由耗尽和切线极限均保持。最后，写 $f=\sum_i h_i f_i$，则
$$
             \psi(h)=(A+1)L_Y(f)-L_X(f)\ge L_Y(f)\quad(h\ge0).
$$
设 $g=f/\|h\|_1$。$g$ 是单窗的凸组合，其方差至多 $V_0$。由远端 Wick 或 [t13w 能量稿 (3)](../../20261211-scale-rigidity/capacity/energy.md#下界)用四点换源直接上盖，$L_Y(tg)\ge t-C V_0 t^3$。具体地在负四点累积量中以任意两个近点配一对，其余一近一远配一对，乘二即为上盖，送远端并用正实部表示。固定小剂量以内保留一半，再用 FKG 单调性，得到 (1) 的最后一式。

对固定两枚窗表，(8) 把所有正指数上的序换成加噪后全部递增读数上的序。若读数支撑半径或表长随分辨率变化，当前噪声不能统一取成单份固定同协方差场。更未证明[主端单边判据](../plane/ratio.md#判据)中的无噪伸缩速度上界。
