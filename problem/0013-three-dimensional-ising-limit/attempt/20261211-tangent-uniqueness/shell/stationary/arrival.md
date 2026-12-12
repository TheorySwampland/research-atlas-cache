# 有严格内点的移动谱带表示

Lacia，t16v。采用本端[定宽 (1)–(4)][packet]、[平均空间 (1)–(3)][space]、[双侧输入 (1)–(6)][inner]和[自伴多项式族 (1)–(6)][pencil]的记号。下文只给**抽象算子例**，检查从移动谱带的上半面交织能否推出 $|D|=1$。没有给出满足原来共同光荷谱极大性、下半面增长和真实磁穿越的例子。这里的 $D$ 是极限速度，与本站其它页的真面磁梯度无关。

## 同时满足多项式与上半面

取单一静止自旋 $j=0$，质量测度 $dM$，$a=\sqrt{2M}$。置
$$
  \mathcal I=L^2(\mathbb R_+,dM;\ell^2(\mathbb Z)),\qquad
  \mathcal O=L^2(\mathbb R^2,d^2x/(2\pi)),\qquad
          B_i=-i\partial_{x_i}.
$$
对平面 Fourier 用正相逆变换和两侧 $d^2x/(2\pi),d^2q/(2\pi)$。取任意实旋转不变 Lipschitz 函数 $h$，满足
$$
        h(x)\ge |x|,\qquad |\nabla h|\le1 .
$$
例如 $h(x)=\sqrt{|x|^2+c^2}$，$c>0$。在 $\mathcal O$ 上定义
$$
 \begin{aligned}
         D&=-\nabla h,\qquad C(r)=B+rD=e^{ir h} B e^{-ir h},\\
         H_0(r)&=\tfrac12(|C(r)|^2+r^2),\qquad
                       \mathbf H(r)=rC(r),\\
         \tau_0&=\tfrac12(1+|D|^2),\qquad \boldsymbol\tau=D .
 \end{aligned}                                                        \tag{1}
$$
实轴五者强对易，能量型域为 $H^1$，逐 $r$ 在 $C(r)$ 的谱点 $q$ 上有
$$
 H_0-|\mathbf H|=\tfrac12(|q|-|r|)^2,\qquad
   2(H_0-n\cdot\mathbf H)-(n^\perp\cdot C)^2=(r-n\cdot q)^2 .
$$
故多项式稿 (1)–(3) 成立，且 $\tau_0,\boldsymbol\tau$ 的矩阵约束取等，见 02 [联合两点 (1) 后][atom]。特别 $2H_0(0)=|C(0)|^2$ 已经是等号。上面 $c>0$ 的例子在整个空间都没有 $|D|=1$ 的非零谱向量。

对实 $r$ 写 $q=k(\cos\phi,\sin\phi)$。先定义等距
$$
 (I_r v)(k,\phi)=\mathbf1_{k>|r|}
   \sum_{m\in\mathbb Z} e^{-im\phi}
        \left(\frac{r+ia}{k}\right)^{|m|}
                  v_m\big((k^2-r^2)/2\big),\qquad a=\sqrt{k^2-r^2}.
$$
确实 $k\,dk=dM$，角测度为概率。置
$$
       U(r)v=e^{ir h(x)}\mathcal F^{-1}(I_r v)(x).
                                                                    \tag{2}
$$
则
$$
 \boxed{\qquad U\in H^\infty(\mathbb C_+;\mathcal B(\mathcal I,\mathcal O)),
        \quad \|U(z)\|\le1,\qquad U(r)^*U(r)=I .\qquad}               \tag{3}
$$
而且对有界质量有限角行测试，$U(z)$ 与 (1) 满足多项式稿 (4) 的全部复参数交织。

先核实边。$C_+(r)=C_1(r)+i C_2(r)$ 的作用在 $I_r$ 上是 $k e^{i\phi}$，令 $m$ 移到 $m-1$。当 $|m-1|>|m|$，系数为 $k^2/(r+ia)=r-ia$，其余时为 $r+ia$。反向按伴随。这正是双侧输入稿 (5) 的 $A_\pm$，两实半轴同一多项式。能量与动量的等式由 $H_0=(k^2+r^2)/2=r^2+M$、$\mathbf H=rC$ 得到。

为证 (3)，令 $v$ 只有固定有限角行及有界质量，配一枚紧支 $L^2$ 输出。对单一 $m$ 做角积分，用 $l=|m|,\ x=R(\cos\theta,\sin\theta)$，得到
$$
   e^{iz h(x)-im\theta} i^{l}
       \int (z+ia)^l\frac{J_l(R\sqrt{z^2+a^2})}{(\sqrt{z^2+a^2})^l}
                                   v_m(M)\,dM .
$$
Bessel 函数的零阶展开后所示商为 $z^2+a^2$ 的整函数。$J_l(w)/w^l$ 是常数乘 $[-1,1]$ 上权 $(1-u^2)^{l-1/2}$ 的 Fourier 变换，故模至多 $C_l e^{|\Im w|}$。由 $|\Im\sqrt{z^2+a^2}|\le\Im z$ 于上半面及 $h\ge R$，任一所取标量配对在上半面至多多项式增长。用实边等距上盖，将配对除以 $(1-i\epsilon z)^{l+2}$，若有多行则取最大 $l$，在上半圆用最大模再令 $\epsilon\downarrow0$。由稠密性得 (3)，边界可先在稠密测试的标量意义识别，再取可数表。交织与上半面型域由多项式稿末节的强制逆和边界唯一性得到。实频率中的有限速度也直接可见。$e^{ib\cdot C(r)}$ 是平移与相位差乘子，相位关于 $r$ 的斜率至多 $|b|$。$\cos(t\sqrt{H_0(r)})$ 先在 $q$ 的 Fourier 框架看，是三变量中余弦波核的变换，三个变量为 $(q,r)$，传播半径 $|t|/\sqrt2$，共轭后相位多付不超过水平位移模，故总宽至多 $|t|$。

## 补回另一支时的反向读数

先取静止和普通角均零。令 $\Phi$ 为各质量分量为一的磁点形式向量，$v_s=e^{-sE}\Phi$，$s>0$。对实 $r$，令 $G=\sqrt{E+M}$ 那一支的 $V(r)$ 在 $0<M<r^2/2$ 用同一相位 $e^{ir h(x)}$，将质量坐标改成 $M=(r^2-k^2)/2$，即将 $I_r$ 的零角版本换为
$$
         \mathbf1_{0<k<|r|}\,v_0((r^2-k^2)/2).
$$
只需这一行，若保留其它行则各取任一角相位使等距。$V(r)$ 与 $U(r)$ 的像正交，两者相加填满 $\mathcal O$。按定宽稿的 $\sqrt{2|r|}$ 和双侧输入稿负轴的 $-i$，两支在 $v_s$ 上合为
$$
 \boxed{\quad
      K_s(r,x)=\frac{\sqrt{2r}}s
             \exp\left(ir h(x)-\frac{s r^2}2-\frac{|x|^2}{2s}\right).
      \quad}                                                       \tag{4}
$$
因为在两片均有 $E=(k^2+r^2)/2$，二维高斯反变换恰是 $s^{-1}e^{-|x|^2/(2s)}$。在下半面取 $-\pi<\arg z<0$，(4) 直接给出唯一全纯延拓，紧 $z$ 集的向量支配用 $h(x)\le h(0)+|x|$。

主端提出检验下半面的热时反向增长。在这个抽象例中，若存在固定 $N,C$ 使
$$
       \|K_s(-iy)\|\le C(1+s^{-1}+y)^N e^{s y^2},
                          \qquad 0<s\le1,\quad y\ge1,                \tag{5}
$$
就迫使 $h(x)=|x|$ 处处，因而 $|D|=1$ 几乎处处。确实若某处 $h(x)>|x|$，取该点的 $b=h(x)>0$，在某个固定开球有 $2b h(x)-|x|^2-b^2\ge c_0>0$。代 $y=b/s$，(4) 在该球除以 $e^{s y^2}$ 后的模至少为 $s^{-1}\sqrt{2b/s}\,e^{c_0/(2s)}$，矛盾。反向取 $h=|x|$ 时，归一后只有 $\exp(-(|x|-sy)^2/(2s))$，径向积分给出 (5)。若只给每一固定 $s$ 独立的常数，此步失效。特别对 $\sqrt{|x|^2+c^2}$，令 $w=\sqrt{|x|^2+c^2}$，$|x|\,d|x|=w\,dw$，只比等号例多付至多 $e^{c^2/(2s)}$。

**范围。** (1)–(3) 表明上半面与一份质量平方配方不足。此页未将一般算子族化到梯度乘法 (1)，没有证明一般磁输入在补齐两支时一定具有 (4) 的核，亦未处理另一支在极限重数中的损失。例子取 $dM$ 只为平面 Fourier 等距和高斯检验，未要求它具有本题真实磁质量的滑动幂。候选链不含此例为真实切线的断言。

[packet]: ../arrival/packet.md
[space]: ../arrival/space.md
[inner]: ../arrival/inner.md
[pencil]: ../arrival/pencil.md
[atom]: ../../../20261211-ising-c4-02-entropy/edge/atom.md
