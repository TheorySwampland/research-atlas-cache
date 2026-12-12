# 穿过已有源时，远点的响应增量也有同一个二次主项

Lacia，ising-max-09。候选。接[同一外表 (1)–(3)](outward.md)（a4314b34）、[四标 (1)–(4)](four.md)（7aa77c7b）、[真球 (1)–(2)、(6)](jump.md)（81d5246e）和[阈值 (2)](threshold.md)（43add4d1）。与真球稿相比，现有输入可以穿过改动区及其余各圈。这里只给一致消失的误差，没有给出真空隔开的幂速。

## 一个内区增量

题定实际磁切线任一正单位，$A,b$ 为非负有界紧支体窗，$v=A+b$，$F(v)<1$。$b$ 支于 $Q_r(o)$，$x\notin Q_R(o)$，$R/r\to\infty$。$A$ 的支撑任意，不要求局部余量。对表 $a$ 写
$$
       P(a)=\frac{\Gamma_{ox}(a)}{h_o(a)},\quad
       L(a)=D_x\log h_o(a),\qquad H(a)=h_x(a).
$$
不带参数时在 $A$ 读。令 $I=J(v)-J(A)$。则有 $\epsilon=\epsilon(r/R)\to0$，使
$$
 \boxed{\begin{aligned}
    P(v)&=(1+O(\epsilon))P,\\
    q_x(v)-q_x(A)&=I P(1+O(\epsilon)),\\
    L(v)&=L+2 I P+
               O\big(\epsilon(\sqrt{H P}+I P)\big),\\
    H(v)&=H+I L+ I^2 P+
               O\big(\epsilon I(\sqrt{H P}+I P)\big).
 \end{aligned}}                                                     \tag{1}
$$
在沿内区任意非负方向增加 $b$ 时，还有
$$
      \boxed{\qquad
        \frac{d H(v)}{d I}
            =L+2 I P+ O\big(\epsilon(\sqrt{H P}+I P)\big).
                 \qquad}                                          \tag{2}
$$
前两式即同一外表的结论。$0\le L\le2\sqrt{H P}$ 由 01 删根 (4)。因此最后一式的误差在 $I$ 很小时仍只付新增量。没有将两份可能很大的 $H$ 各自取相对误差再相减。

## 同一枚远处真球

取比 $x$ 更远的点 $y$，最终在每行送至无穷。对两张表在 $y$ 处同时装磁荷为 $p$ 的小球，$0<p<1/q_y(v)$。可直接取 $y$ 在该行全部支撑之外。由真球稿，两合表都可行。用同一外表 (1) 比较装球后两表的 $\Gamma_{ox}/\Gamma_{ob_y}$，其中 $b_y$ 为该球方向。对球内各点先交叉相乘再积分。按该稿及四标 (3)，在任一原表 $a=A,v$ 上有
$$
 \begin{aligned}
   \Gamma_{ox}(a+b_y)&\longrightarrow
              \Gamma_{ox}(a)+w\,D_x\Gamma_{oy}(a)
                       +w^2\Gamma_{oy}(a)\Gamma_{xy}(a),\\
   \frac{\Gamma_{o b_y}(a+b_y)}{D_{b_y} J(b_y)}
                &\longrightarrow \frac{\Gamma_{oy}(a)}{(1-p q_y(a))^2},
          \qquad w=\frac{p}{1-p q_y(a)} .
 \end{aligned}
$$
首行是同一小球配分比对 $o,x$ 的混合导数。故取两行的商并除以 $p^2$ 后，
$$
    (p^{-1}-q_y(a))^2\frac{\Gamma_{ox}(a)}{\Gamma_{oy}(a)}
        +(p^{-1}-q_y(a))D_x\log\Gamma_{oy}(a)+\Gamma_{xy}(a)
$$
在两表的比为 $1+O(\epsilon)$。该误差与球强度无关，两表的改变仅在 $Q_r$ 内。

写 $G_y=G(o,y)$。取 $p^{-1}=q_y(v)+uG_y$，$u>0$。除以 $G_y$ 后逐行送 $y$ 至无穷，按远标定义及固定行的点标极化，$q_y/G_y\to J$，$\Gamma_{iy}/G_y\to h_i$，$D_x\Gamma_{oy}/G_y\to J_{ox}$。可先以格上远标和分离的平滑点标读，再取点极限。由此对任意 $u\ge0$ 有
$$
  u^2 P(v)+u L(v)+H(v)
     =(1+O(\epsilon))[(u+I)^2P+(u+I)L+H] .                        \tag{3}
$$
零由连续性。先取 $u=0$ 得 $H(v)\lesssim H+I^2P$。再取 $u=\sqrt{H/P}+I$，用第一式和零次项的相对比较扣除二次和常数项，得到 (1) 中 $L(v)$ 的估计。

## 改动区内换标

在 $v$ 上给任一 $i\in Q_r(o)$，由四标 (2) 取两外标 $x,\infty$，有
$$
    \frac{J_{ix}(v)}{2\sqrt{\Gamma_{ix}(v)h_i(v)H(v)}}
        =\frac{J_{ox}(v)}{2\sqrt{\Gamma_{ox}(v)h_o(v)H(v)}}
                                                       +O(\epsilon).
$$
以四标 (1) 换 $\Gamma_{ix}/h_i$ 后，左边所读的 $J_{ix}(v)/h_i(v)$ 等于 $L(v)+O(\epsilon\sqrt{P(v)H(v)})$。沿非负内标积分并用 (3) 的上盖，得 (2)。最后用 $I$ 为时钟积分得 (1) 末行。

## 远处加量时

保持 $b$ 固定，往 $A$ 的 $x$ 处加量。写 $N=h_o(A)$，$I>0$。从 (1) 末行精确微分 $I/N$ 的商式，得到
$$
 \boxed{\quad
    \left|D_x\frac{I}{N}-\left(\frac I N\right)^2\Gamma_{ox}(A)\right|
         \le C\epsilon\frac I N(\sqrt{H P}+I P).
       \quad}                                                       \tag{4}
$$
此处 $D_x I=H(v)-H$，$D_x\log N=L$，所以被消去的是 $I L$ 项。可把 (4) 以任意支在外面的非负紧支方向积分，用 Cauchy 处理平方根项。即使根隙消失，首项系数仍为一。
