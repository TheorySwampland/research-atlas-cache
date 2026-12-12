# 片内来源的一阶矩与二阶余量

用 t16y 的[正高度来源 (1)–(7)](../../../20261211-scale-rigidity/traceprobe/flow.md)、[来源密度 (1)–(3)](../../../20261211-scale-rigidity/traceprobe/interior.md)、[位置矩 (1)–(4)](../../../20261211-scale-rigidity/screen/moment.md)、[共同代数 (1)–(3)](../../../20261211-scale-rigidity/traceprobe/common.md)、[二次权 (4)](../../../20261211-scale-rigidity/traceprobe/bracket.md)及 t13v [仿射权 (1)](../../../20261211-ising-kac-fold/generator/loss.md)的候选输入。在同一条真面磁切线上工作。

记 $D$ 为有界开面矩形的有限并，$a_D$ 为远端磁荷在 $\xi_D$ 上的预测，采用上引记号
$$
      u(x,t)=E[X(x,t)a_D],\quad
      q_D(x)=E[\xi(x)a_D],\quad
      l_D(x)=E[V(x)a_D],\qquad q_D|_D=1 .
$$
$\mu_D(x,t,y),\nu_D(x,y)$ 分别为正高度和零高度的来源密度，$y\in D$。下文的 $\mathcal L_D$ 是这些密度上的积分算子，与法向通量 $L_w$ 区别。

## 正高度的重心式

当 $t>0$，
$$
 \boxed{\quad
      \int_D \mu_D(x,t,y)\,dy=-\partial_t u(x,t),\qquad
      \int_D(y-x)\mu_D(x,t,y)\,dy=t\nabla_x u(x,t).
       \quad}                                                       \tag{1}
$$
第一式是正高度稿 (2)。第二式用 $L_{y_i}$ 作用在 $m_t(f)=e^{-tA}\xi(f)$ 上的刚体式
$$
        L_{y_i}m_t(f)=A m_t(x_i f)+t\,m_t(-\partial_i f).
$$
与 $a_D$ 配对并抵消第一式即得。可先用固定正高度体窗测试。$y$ 限于固定有界片，仿射权用共同截断即可。商掉 $t$ 后，在第一位置的分布意义下
$$
           \frac1t\int_D(y-x)\mu_D(x,t,y)\,dy
                           \longrightarrow\nabla q_D(x).
                                                                    \tag{2}
$$
尤其右端在 $D$ 内等于零。这里未用 $\int|y-x|\nu_D(x,y)\,dy$ 有限。恰在方片的中间固定比例内区，[来源密度 (2)](../../../20261211-scale-rigidity/traceprobe/interior.md)给 $\nu_D(x,y)\asymp 1/(R|y-x|^3)$，$R$ 是半宽，故上述绝对矩发散。

同时有一个积分恒等式，对 $T>0$，
$$
    \int_0^T\!\int_D(y-x)\mu_D(x,t,y)\,dy\,dt
                =\nabla_x\int_0^T t\,u(x,t)\,dt .
$$
若只取左端，可以送 $T\uparrow\infty$，因 $D$ 有界且 $\int_0^\infty\int_D\mu_D=q_D$。右端只能按梯度理解，标量势可能发散。

## 补过一次项的位置算子

任取实光滑函数 $b$，对于第一位置紧区只需 $b$ 在该区与 $\overline D$ 的凸包附近有界二阶导数。置
$$
 \begin{aligned}
   W_b(x,y)&=b(y)-b(x)-\nabla b(x)\cdot(y-x),\\
   \mathcal L_D b(x)&=\int_D W_b(x,y)\nu_D(x,y)\,dy .
 \end{aligned}
$$
这是绝对积分，函数值按几乎处处理解。对任意光滑紧支面窗 $f$，
$$
 \boxed{\begin{aligned}
    \lim_{t\downarrow0}\iint f(x)
         \frac{b(y)-b(x)}{t}\mu_D(x,t,y)\,dy\,dx
      &=\int f\,\mathcal L_D b+\langle\nabla q_D,f\nabla b\rangle\\
      &=E[a_D\,\mathcal D_{b,1}\xi(f)] .
 \end{aligned}}                                                     \tag{3}
$$
最后一式对 $b$ 取光滑紧支，或二次以下多项式。更一般的 $b$ 可先作在两片附近恒一的大截断。若 $\operatorname{supp}f\subset D$，则 (3) 等于 $\int f\mathcal L_D b$，没有一阶项。

为证极限，先有离对角的弱极限 $\mu_D/t\to\nu_D$。这是正高度稿由单环极限识别来源的步骤，也可按位置矩 (1) 对互隔的张量窗直接用[单环的正高度入口](../../../20261211-scale-rigidity/traceprobe/bracket.md#单磁腿抵达平面)。紧集上一致质量上盖给任意连续测试。另有
$$
   \iint f(x)\frac{|x-y|^2}{2t}\mu_D(x,t,y)\,dy\,dx
            \longrightarrow\int f(x) l_D(x)\,dx
            =\iint f(x)\frac{|x-y|^2}{2}\nu_D(x,y)\,dy\,dx .
$$
左边极限直接是二次权 (4) 与 $a_D$ 配对，右边等式用位置矩 (2)。故以 $|x-y|^2$ 作权后没有对角余量。用任意非负紧支窗包住 $|f|$，先去掉固定细对角，再用上述两式控制其内误差，便可把该权换为 $W_b$。加回 (2) 即得首行。共同代数的 $\mathcal D_{b,1}$ 在原始磁窗上是 $\xi(-\operatorname{div}(f\nabla b))+J(f(x)W_b(x,y))$。按位置矩的分离配对再用二次消失去对角，给出末行。

## 正性及所缺的比较

在 $D$ 上，$\mathcal L_D$ 消去一切仿射函数，对凸函数非负。在满足积分公式且 $b(x)$ 是全片最大值的内点有 $\mathcal L_D b(x)\le0$。对光滑实 $b,c$，
$$
 \begin{aligned}
   \mathcal L_D(bc)-b\mathcal L_D c-c\mathcal L_D b
       &=\int_D(b(y)-b(x))(c(y)-c(x))\nu_D(x,y)\,dy,\\
   \mathcal L_D(|\cdot|^2/2)(x)&=l_D(x)\asymp1 .
 \end{aligned}                                                       \tag{4}
$$
后式常数不依赖几何。在方片中间固定比例的内区，矩阵
$$
             \tfrac12\int_D(y-x)(y-x)^{\mathsf T}\nu_D(x,y)\,dy
$$
的全部特征值有统一正常数上盖和下盖。上盖用迹，任意方向的下盖在以 $x$ 为心、半径为方片半宽充分小固定倍的圆环积分前述 $r^{-3}/R$ 下盖。此处没有从算子形式断言样本过程存在或唯一。

按 t16y [嵌套片判据 (1)](../../../20261211-scale-rigidity/traceprobe/scalar.md)，若对所有 $D\subset E$，$\mathcal L_E(|\cdot|^2/2)-\mathcal L_D(|\cdot|^2/2)$ 在 $D$ 上有同一个方向的符号，已足够证明 C。由 (3) 可只用正高度两来源的差，且两份极限中的 $b(y)-b(x)$ 可共同加上任意光滑线性项 $v(x)\cdot(y-x)$。例如取 $b=|\cdot|^2/2$，可换成 $|y-c|^2/2-|x-c|^2/2$，$c$ 是任意固定中心。目前仍无法消去旧片内的项。即使两份来源本身都非负，也没有得到其在旧片内的差有符号。
