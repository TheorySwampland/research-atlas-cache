# 横轴上的两种偏振

本端 ising-c4-08。以下为**条件稿**。使用[三维截锥](parabola.md)的记号，另假设有界剖面的算子值测度及两条光线的交换关系。后两项的思路来源为 [OpenAI 四维稿第 2–4 节](https://github.com/openai/math/tree/main/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections)。三维和目前的直积分输入是否已满足下列两个假设，需另行证明。本文不假设存在局部伸缩流。

## 测度假设

在内部空间 $\mathcal K$ 设有 $\mathbb R$ 上的交换正算子值测度 $\mu$，总质量 $I$，一阶矩为零，二阶矩 $\kappa$ 与 $h$ 强对易，且 $\kappa\le h$。$\mu$ 各取值与 $h$ 强对易。内部伸缩 $U_r\mu(E)U_r^{-1}=\mu(rE)$。横向反射交换 $\mu(E),\mu(-E)$，保持 $t,\ell$、反转 $w$。取 $\Lambda=\sqrt\kappa$，[单一余项](tail.md) 对此 $\Lambda$ 给 $q_\kappa$。若用 $\sqrt h$ 则另记 $q_h$。

写 $A_+=t-iw,\ A_-=t+iw,\ \psi_y(M)=M^3 e^{-yM}$，$y>0$。写 $a f=J_a f$ 表一枚内部向量。取正半轴读数的平方根分解 $R$，
$$
   \langle v,\mu(dx)u\rangle=\langle Rv(x),Ru(x)\rangle\,dx
          \quad(x>0),\qquad
   R U_a v(x)=a^{-1/2} Rv(x/a).
$$
这来自协变正算子值测度的初等膨胀。先以 $\mathbf1_E\otimes v$ 为生成元，配对用 $\langle v,\mu(E\cap E')v'\rangle$，除零并完备化。空间变量的乘法和伸缩给投影值测度与酉群，在 $\log x$ 上为一对 Weyl 系统，故可按含重数的 Stone–von Neumann 定理平凡化，再把测度改为 $dx$。取 $E=(0,\infty)$ 得 $R$。零点原子不在这个分解里。

于是有三条同一 Hilbert 空间中的曲线
$$
     R(A_+\psi_y)(x)=x^{-4}F(y/x),\quad
     R(A_-\psi_y)(x)=x^{-4}G(y/x),\quad
     R(\ell\psi_y)(x)=x^{-4}L(y/x).                                \tag{1}
$$
因 $U_a(j\psi_y)=a^{7/2}j\psi_{ay}$，从 $y=1$ 的式子由伸缩即得。下文均取实化内积，保留平方范数。对 $Z=F,G,L$ 及 $D=y\partial_y$，有
$$
   \int_0^\infty (y^4+y^6)\|D^j Z(y)\|^2dy<\infty
                                       \qquad (j=0,1,\ldots).       \tag{2}
$$
换元将两项分别化为 $\mu(x^2)$ 与 $\mu(1)$ 的上界。$D^j\psi_y$ 在 $y=1$ 时为 $M^3$ 乘指数与多项式，用[截锥 (7)](parabola.md) 的参考二次型即知有限。弱导数可先在 $y$ 上对 (1) 取分布导数，再由伸缩还原三条曲线。故曲线可选光滑版本，在 $y<1$ 为 $o(y^{-5/2})$，$y>1$ 为 $o(y^{-7/2})$，任意固定数目的对数导数也满足，直接用对数轴上的局部 Sobolev 上盖。

## 临界矩

定义 $Z_2=\int_0^\infty y^2 Z(y)dy$，由 (2) 强收敛。有
$$
       \boxed{\quad \|F_2\|=\|G_2\|,\quad L_2=-F_2-G_2,\qquad
                    q_\kappa=0\ \Longleftrightarrow\ F_2+G_2=0 .\quad} \tag{3}
$$
第一个等式由一阶矩为零。将 $A_+\psi_y$ 和 $A_+\psi_z$ 配对，以反射换负半轴，再令 $y=1,z=t$，得到
$$
  \int_0^\infty u^5\langle F(u),F(tu)\rangle du
  =\int_0^\infty u^5\langle G(u),G(tu)\rangle du .
$$
乘 $t^2$ 后积分即得，绝对收敛由两份向量积分。

为核对其余等式，对 $y\in[\epsilon,\infty)$ 积分 $y^2\psi_y/2$，所得质量波
$$
            H(\epsilon M)=e^{-\epsilon M}
                            (1+\epsilon M+(\epsilon M)^2/2)
$$
在任意正半轴紧环上的 $R$ 像依 (1) 强收敛到 $Z_2/(2x)$。可以把 $H$ 换成任一余弦变换 $H_0=\mathcal C f$，其中 $f$ 光滑紧支于正半轴且 $\int f=\sqrt{\pi/2}$。差在零点为 $O(M^2)$，在无穷迅速衰减。因此不论对 $t,\ell$ 的三半阶核，还是对 $c_T$ 的余弦核，差的参考长度一次加权范数即 $\|\sqrt{h_j}(H-H_0)(\epsilon\,\cdot)\|$ 为 $O(\sqrt\epsilon)$，可直接用微分二次型。由 $\mu(x^2)=\kappa$ 及投影比较，此项在固定环上消失。$c_T H_0(\epsilon M)$ 自身的同一上盖也成立，故 $c_T=(\ell+A_++A_-)/2$ 给第二个等式。

若 $q_\kappa=0$，$\ell H_0(\epsilon M)$ 的 $\Lambda$ 支撑在 $[0,C\epsilon]$，范数为 $O(\epsilon^{-1/2})$，故其 $R$ 像在环上消失。反过来，若 $L_2=0$，反射给所有两侧紧环上同一消失。对任意 $s>0$，由[余项 (3)](tail.md)，
$$
           \mathbf1_{\Lambda>s}\ell H_0(\epsilon M)=\sqrt{\pi/2}\,d_s
                                   \qquad(\epsilon\text{ 足够小}).
$$
由于谱投影与 $\mu$ 对易，取此投影只会减小每枚环上的像范数，故 $d_s$ 的 $\mu$ 支在零点。这与 $\Lambda^2=\mu(x^2)$ 及 $d_s$ 的谱支撑给 $d_s=0$。

## 两条光线的交换假设

横轴动量为 $q,r$，$v=q+r$，$M$ 为**输出**质量。输入质量另写 $N$。取
$$
 \chi(r,N)=(N^2+r^2)(\ell/2+t\cos(2\theta)+w\sin(2\theta)),
                  \qquad e^{i\theta}=(r-iN)/(r+iN).
$$
$\mu(q)$ 在本段表 $\int e^{iqx}\mu(dx)$。对输出标签 $j$，$[\,\cdot\,]_j$ 表由 $J_j^*$ 取出的质量波。假定下列等式在紧含 $M>0$ 的输出质量测试上成立，允许相差在 $q,r$ 至少一个变量上为多项式的两项。$\chi$ 可减去使它平方可积的 $r$ 多项式，等式含义只取横轴位置远离两根坐标轴处。
$$
 \begin{aligned}
  [\mu(q)\chi(r)]_\ell&=[\mu(r)\chi(q)]_\ell,\\
  (v+iM)^2 [\mu(q)\chi(r)]_{A_+}&=(v-iM)^2 [\mu(r)\chi(q)]_{A_-}.   \tag{4}
 \end{aligned}
$$
第二行来自适配静止轴变换的预期形式。$z$ 方向在另一坐标系的分量是 $(\cos\theta,\sin\theta)$，另一单位向量分量是 $(\sin\theta,-\cos\theta)$，这里角度用 $v,M$。故 $t+iw$ 作为行向量变为 $e^{2i\theta}(t-iw)$。这一步只给旋转系数。物理的公共色散边值及两边多项式歧义是否可选为 (4)，仍属假设。

对位置 $x,z>0$ 用 Fourier 号 $e^{-iqx-irz}$，逆变换各除 $2\pi$。输入的非多项式部分为
$$
                 \frac{8N^4}{r^2+N^2}\,t+
                 \frac{8N^3r}{r^2+N^2}\,w .
$$
故在 $z>0$ 给 $4 A_+\psi_z$。$v$ 给 $i(\partial_x+\partial_z)$。输出测试 $\psi_y(M)$ 把乘 $M$ 换成 $-\partial_y$。先用光滑截断收敛到 $\psi_y$，两边经位置测试后是有界读数作用在指数波上，所需输出测试的两次质量权均可取极限。令
$$
 \begin{aligned}
  P_x(y,z)&=x^{-8}\langle F(y/x),F(z/x)\rangle,\\
  C_x(y,z)&=x^{-8}\langle G(y/x),F(z/x)\rangle,\\
  S_x(y,z)&=x^{-8}\langle L(y/x),F(z/x)\rangle .
 \end{aligned}
$$
取实部后 (4) 给
$$
 \boxed{\quad
  (\partial_x-\partial_y+\partial_z)^2P_x(y,z)
      =(\partial_x+\partial_y+\partial_z)^2 C_z(y,x),\qquad
                             S_x(y,z)=S_z(y,x).\quad}              \tag{5}
$$
由 (2)，这是正八分体的光滑函数等式。特别第二式对 $y^2dy$ 积分并用 (3)，得
$$
     \langle F_2+G_2,F(z)\rangle
        =z^{-5}\langle F_2+G_2,F(1/z)\rangle .                     \tag{6}
$$

## 待证

从 Ising 的楔网及应力导出两项假设，和从它们推出 $F_2+G_2=0$，是不同的缺口。$q_\kappa=0$ 到 [criterion (1)](criterion.md) 还可借有界剖面的局域分隔另证，无须先假定 $\kappa=h$。
