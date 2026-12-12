# 小旋转下两个 Hardy 值域的严格损失

Lacia，ising-12。针对 06 [最小公共倍数 (3)–(6)](../../20261211-c4-06-exterior-response/disk/hardy.md)及本端[条带 (4)–(5)](../strip.md)的抽象算子步骤。取 $t=e^z$ 后条带换成下半平面 $\mathbb C_-$，用满足 $|t^{-1/2}|^2|dt|=|dz|$ 的半密度变成普通向量 Hardy 空间。单个乘子最右端的常值酉不改变值域。记 $\mathscr H=H^2(\mathbb C_-;\mathcal H)$，$k_w$ 为标量评价向量，内积右线性。

## 结论

存在可分 Hilbert 空间上的 $A\ge1$、圆群酉表示 $U_\theta=e^{i\theta S}$ 和单位向量 $f$，$S$ 的频率只用 $0,1,2,3$。照条带稿的几何参数取
$$
   \theta=2\arctan(1/R),\quad \lambda=1+R^{-2},\quad
   A_R=\lambda U_\theta A U_\theta^*,\quad
   B_R=\lambda U_{-\theta} A U_{-\theta}^* .
$$
两者均按**范数预解**趋于 $A$。置
$$
   \mathcal V_R=e^{i A_R/t}\mathscr H\cap e^{-it B_R}\mathscr H,\qquad
   \mathcal V_\infty=e^{i(1/t-t)A}\mathscr H,\qquad
           P_R=P_{\mathcal V_R}.
$$
每个固定 $R>1$ 的共同紧谱向量在 $\mathcal H$ 中稠密，且 $f$ 本身对所有充分大的 $R$ 及两份荷都有**同一紧谱上盖**。但在 $w=-i$ 同时有
$$
 \boxed{\begin{aligned}
   \limsup_{R\to\infty}\|P_R k_w f\|^2
       &< \|k_w\|^2\|e^{-2A}f\|^2,\\
   \liminf_{R\to\infty}\inf\{\|F\|^2:F\in\mathcal V_R,\ F(w)=f\}
       &> \|k_w\|^{-2}\|e^{2A}f\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
右侧都是极限交的精确值。第二行左侧有共同有限上盖。因而 06 (6) 的谱堆积确能发生，即使在有界角动量、测试向量对两荷的谱都一致紧的情形。反测未满足题定模型的 Lorentz 仿射协变，下文仅排除由这里列出的算子性质推出连续性。

## 四维平面

取
$$
      \mathcal H=\mathbb Cp\oplus\mathbb C f
                     \oplus\bigoplus_{j\ge1}\mathbb C_j^4 ,
$$
$p,f$ 为正交单位向量。$S$ 在 $p,f$ 上为零，在每个四维块上为 $\operatorname{diag}(0,1,2,3)$。各块内取
$$
          d(x,y)=(x,y,x+y,x+\tfrac34 y),\qquad
          E=\{d(x,y):x,y\in\mathbb C\}.
$$
写 $d_j,E_j$ 表其在第 $j$ 块中的拷贝。令 $r\in E$ 满足 $\langle r,d(x,y)\rangle=y$，$h=\sum_{j\ge1} c_j r_j$，其中 $c_j=c/j$ 取正常数 $c$ 使 $\|h\|=1$。

取一个充分小的**固定** $\delta>0$，酉 $W$ 只在 $h,p$ 平面中作旋转，
$$
   W h=\cos\delta\,h+\sin\delta\,p,\qquad
   P=Wp=\cos\delta\,p-\sin\delta\,h,\qquad
   z=Wh-h .
$$
故
$$
                Wd_j(x,y)=d_j(x,y)+ c_j y z .                       \tag{2}
$$
给 $A$ 的互相正交谱块 $WE_j$ 赋值 $m_j=10+\log^2(j+1)$，给 $(f+P)/\sqrt2,(f-P)/\sqrt2$ 分别赋值 $1,2$，其余正交补赋值 $1$。这定义正自伴算子。$f$ 为角动量零，且对 $A_R,B_R$ 只用两个谱点 $\lambda,2\lambda$。$S$ 有界保证 $U_\theta$ 范数连续，标量换元 $x\mapsto(1+\lambda x)^{-1}$ 在 $x\ge1$ 一致收敛，所以范数预解收敛。

任意固定 $0<\theta<\pi/2$，两个平面 $U_{\pm\theta} E$ 无交。令 $u=e^{2i\theta}$。要有 $U_{2\theta} d(x,y)\in E$，前两坐标迫使目标为 $d(x,uy)$。第三坐标要求 $y=-(u+1)x/u$，第四坐标的差于是为 $(u-1)^3 x/4$，故只能 $x=y=0$。于是两份四维块的合成映射
$(v_+,v_-)\mapsto U_\theta v_++U_{-\theta}v_-$，$v_\pm\in E$，最小奇异值为某 $b_\theta>0$。这项不对角度一致。

把全部 $j>N$ 的这些合成映射直和。插入 (2) 的 $W$ 后，改变的算子范数至多 $C(\sum_{j>N} c_j^2)^{1/2}$。故 $N$ 充分大时，合成像仍闭，系数范数至多是像范数的 $2/b_\theta$ 倍。任一固定向量在此像上的投影趋零，确实在单位像向量上，未改变的部分只读 $j>N$ 的尾，改变的部分按刚才的范数估计趋零。取正交补得到
$$
 operatorname*{s-lim}_{N\to\infty}
   P_{\,\mathbf1_{[0,\lambda m_N]}(A_R)\mathcal H
             \ \cap\ \mathbf1_{[0,\lambda m_N]}(B_R)\mathcal H}=I
                       \qquad(R\text{ 固定}).                       \tag{3}
$$
每个这样的共同紧谱向量 $v$ 可乘任意 $e^{i b(1/t-t)}g(t)$ 放入 $\mathcal V_R$，$b$ 取该谱上盖，$g\in H^2$ 标量。确实分别提出任一单侧因子，剩余在该谱带内为收缩。因此交在每个内点都有稠密评价像，对 $f$ 取 $b=4$ 即给 (1) 第二行的共同有限上盖。

## 会留下的相消方向

沿全部 $R\to\infty$ 取 $j=\lfloor1/\theta\rfloor$，$u=e^{2i\theta}$，$y=-(u+1)/u$。置
$$
      v_+=U_\theta Wd_j(1,y),\qquad
      v_-=U_{-\theta} Wd_j(1,uy).
$$
两者范数一致有界，分别是 $A_R,B_R$ 在同一高谱值 $\lambda m_j$ 的向量。由第三、四坐标的计算和 (2)，有
$$
   \frac{v_+-v_-}{2i\theta c_j y}
     =\frac{U_\theta z-uU_{-\theta}z}{2i\theta}
           +O\left(\frac{\theta^2}{c_j}\right)
       \ \longrightarrow\ \ell=(S-I)z
                              \qquad\text{强}.                       \tag{4}
$$
这里 $c_j\asymp\theta$。极限满足 $\langle \ell,f\rangle=0$，$\langle\ell,P\rangle=-\delta+O(\delta^2)\ne0$。因此 $\ell$ 不在一切低谱的正交补中。

若 $F_R\in\mathcal V_R$ 且 $\sup\|F_R\|<\infty$，则对每个固定 $t\in\mathbb C_-$，
$$
      |\langle v_\pm,F_R(t)\rangle|
         \le C_t \exp[-\lambda m_j
                               \min(\Im(1/t),-\Im t)] .
$$
这是分别在两份内函数中提出左因子并用等距性。右端比任何 $\theta$ 的正幂都小。故由 (4)，任何弱聚值 $F$ 都满足
$$
            \boxed{\qquad
                   F\in\mathcal V_\infty,\qquad
                   \langle\ell,F(t)\rangle=0
                                \quad(t\in\mathbb C_-).
                   \qquad}                                       \tag{5}
$$
说明第一句。单侧内乘及其伴随各自强收敛，可在实边用有界收敛和 Hardy 正交投影。故 $F$ 在两份极限像的交里。此交正好是 $\mathcal V_\infty$。在每一 $A$ 谱块改为标量 $a$，将 $F$ 除以 $e^{ia(1/t-t)}$。在 $|t|\le1$ 以第一份分解估计，模至多为 $e^a$ 乘去掉第一份后的 Hardy 函数的模。在 $|t|>1$ 用第二份同样估计。因此所得商有一致水平线二次范数，属于 Hardy 空间，边值范数等于原范数。最后对正交谱块求和，不要求 $e^a$ 在各块上一致。

## 两处严格性

记 $B(t)=e^{i(1/t-t)A}$，$w=-i$。$P_\infty k_w f=B(t)k_w(t)e^{-2A}f$，其在 $w$ 的值为 $\|k_w\|^2 e^{-4A}f$，与 $\ell$ 的配对非零。令 $\mathcal N$ 为 (5) 中的闭子空间，则
$$
  \limsup\|P_R k_w f\|\le\|P_{\mathcal N}k_w f\|
                                     <\|P_\infty k_w f\|.
$$
第一步沿上极限列取各交中的单位最佳测试，抽弱收敛子列并用 (5)。第二步因准确投影不在 $\mathcal N$ 中。

在 $\mathcal V_\infty$ 内满足 $F(w)=f$ 的唯一最小范数向量为
$$
              F_*(t)=B(t) e^{2A} f\, k_w(t)/\|k_w\|^2 .
$$
这是去掉等距乘子后的一点评价最小化。$F_*(w)=f$ 本身虽正交于 $\ell$，但 $F_*(-2i)$ 是 $e^{-A/2}f$ 的非零倍，与 $\ell$ 配对非零。故 (5) 所限的同一仿射截面的最小模严格更大。沿下极限取有限 $R$ 的有界最佳列，弱极限仍在此截面上，由弱下半连续性得 (1) 第二行。此处使用了极限向量函数在**另一内点**的约束，单查 $f$ 的两份紧谱条件看不到它。

**附加正则性。** 有限块支撑、$p,f$ 张成的向量，经圆群任意旋转后都在 $A$ 的所有多项式幂域，因 $\sum_j m_j^{2k}c_j^2<\infty$。整个快速衰减域 $\bigcap_k\operatorname{Dom}A^k$ 未必被 $U_\theta$ 保持。这里没有假设高谱之间指数角界，也没有构造同时使两方向荷作相反伸缩的楔推进或实际的临界 Ising 切线。
