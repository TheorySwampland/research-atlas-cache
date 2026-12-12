# 双随机接触核的空间熵恒等式

沿用[两份自旋的接触桥](../../20261211-tangent-uniqueness/transport/diagonal.md)与[共同报告](../../20261211-tangent-uniqueness/higher/common-report.md)。本页只用有限维联合律的正核形式，可直接用于原自旋或各自另加白噪声的[报告桥](../../20261211-tangent-uniqueness/higher/sinkhorn.md)。格距、两份边际和观测强度不必相同。结论是一个精确的空间互信息预算，还没有由此证明跨格距局部预测。

## 任意剖面

在有限坐标集上给定
$$
 d\pi=\exp\Big(\sum_i\lambda_i X_iY_i\Big)\,d\alpha(X)\,d\beta(Y),
 \qquad \lambda_i>0.
$$
边际分别为 $P,Q$。本页只考虑有限支撑或加标准高斯的有限混合边际。取相互独立且与两层独立的标准高斯 $G_i$。对任意实向量 $t$ 置
$$
 p_i=e^{t_i/2},\quad q_i=\lambda_i e^{-t_i/2},\qquad
 W=pX+qY+G,\quad U=pX+G,\quad V=qY+G .
$$
乘积逐坐标计算。联合律在给出 $W$ 后拆成两个独立后验，因为 $p_iq_i=\lambda_i$。记
$$
 m=E[pX\mid W],\quad n=E[qY\mid W],\qquad
 H=\operatorname{Cov}(pX\mid W),\quad J=\operatorname{Cov}(qY\mid W).
$$
于是 $\nabla m=H,\ \nabla n=J$。尤其
$$
 H=\operatorname{Cov}(pX\mid Y,U),\qquad
 J=\operatorname{Cov}(qY\mid X,V).
 \tag{1}
$$
两者都含原边际以外的资料，尚不能直接套用单先验的后验屏蔽。

令 $F(t)$ 为 $W$ 的微分熵。设 $\partial_A=\sum_{i\in A}\partial_{t_i}$，$A,B$ 不交。则
$$
 \begin{aligned}
 2\partial_A F(t)&=E\operatorname{tr}(H_{AA}-J_{AA}),\\
 -2\partial_B\partial_A F(t)
   &=E\big(\|H_{AB}\|_{\rm HS}^2+\|J_{AB}\|_{\rm HS}^2\big).
 \end{aligned}                                                       \tag{2}
$$
事实上条件独立给出
$$
 F(t)=h(G)+I(X;Y)+I(X;U\mid Y)+I(Y;V\mid X).
 \tag{3}
$$
这里 $I(X;W)=I(X;Y,W)=I(X;Y)+I(X;U\mid Y)$，反向同理，二者相加要扣回 $I(X;Y)$。对每个条件高斯通道用互信息导数和平均后验方差导数即得 (2)。后一个导数具体为
$$
 \partial_{t_j} EH_{ii}=\mathbf1_{i=j}EH_{ii}-E H_{ij}^2,\qquad
 \partial_{t_j} EJ_{ii}=-\mathbf1_{i=j}EJ_{ii}+E J_{ij}^2 .
$$
两个高斯导数也可直接把某坐标观测改写成增量为独立白噪声的连续报告。后验均值的鞅系数为相应条件协方差，平方括号给出第二个导数。似然对数的 Itô 漂移给出第一个导数。有限四阶矩足以在紧参数区间取积分，参见[后验方差导数](../../20261211-tangent-uniqueness/entropy/density.md)。

## 两个方向的全部强度

固定其余坐标 $C=(A\cup B)^c$ 的任意剖面，$W_C$ 可空。记 $Z=W_C$，$D=A\cup B$。则
$$
 \boxed{\begin{aligned}
 \frac12\int_{\mathbb R^2}
     E\|H_{AB}(t+u{\bf1}_A+v{\bf1}_B)\|_{\rm HS}^2\,du\,dv
     &= I(X_A;X_B\mid Y_D,Z),\\
 \frac12\int_{\mathbb R^2}
     E\|J_{AB}(t+u{\bf1}_A+v{\bf1}_B)\|_{\rm HS}^2\,du\,dv
     &= I(Y_A;Y_B\mid X_D,Z).
 \end{aligned}}                                                       \tag{4}
$$
这里 $H,J$ 在各自参数下取平均，积分可以先在有限矩形上做。给出 $Z$ 后，$X_C,Y_C$ 的交叉项已消，分别积分掉它们，留下的 $D$ 内联合律仍是接触桥。因而对第一行先给出 $Y_D,Z$，此后 $X_D$ 只有独立的高斯报告 $U_D$。将两组的报告在低、高两端嵌套，(2) 中 $H$ 的积分除以二等于
$$
 I(U_A^{\rm high};U_B^{\rm high}\mid
           Y_D,Z,U_A^{\rm low},U_B^{\rm low}).
$$
这是两组报告对同一先验的互信息混合差，高强度可用低强度加独立增量实现。低端强度趋零时费用至多各自信号二阶矩乘低端强度的一半之和。高端趋无穷时，除以已知的信号系数可在均方恢复原坐标。由数据处理及给定 $Y_D,Z$ 后互信息的下半连续性得到 (4)。第二行在相反方向积分。

另有一个不含积分的恒等式
$$
 \boxed{\begin{aligned}
 & I(X_A;X_B\mid Y_D,Z)+I(Y_A;Y_B\mid X_D,Z)\\
 &\quad+I(X_A;Y_B\mid Z)+I(Y_A;X_B\mid Z)\\
 &=I(X_A;X_B\mid Z)+I(Y_A;Y_B\mid Z).
 \end{aligned}}                                                       \tag{5}
$$
直接展开熵，左边减右边为
$$
 I(X_A;Y_B\mid X_B,Y_A,Z)+I(X_B;Y_A\mid X_A,Y_B,Z)=0 .
$$
最后的两个条件独立来自接触桥的因子分解。若 $C$ 取端点剖面，也可以直接固定其中每个坐标的 $X_i$ 或 $Y_i$，另一层积分掉，同一分解和 (4)–(5) 继续成立。

特别地对真正二分 $D$ 为全域，(4) 两项加起来至多为 $I_P(A;B)+I_Q(A;B)$，与完整耦合强度无关。对于加噪报告边际，这里能直接代入[单边界面估计](../../20261211-tangent-uniqueness/entropy/interface.md)。一旦要取 $A,B$ 正距分离，右侧通常包含中间剖面 $Z$，它并非某一真实边际的单层观测。另一个限制是 (4) 只给出二维强度积分，尚未给沿共同时间的对角值上盖。
