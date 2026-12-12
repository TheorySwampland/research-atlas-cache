# 任意目标的报告梯度与空间余量

本页加强 t16v [面报告 (2)、(6)–(8)][trace]的目标范围，去掉被预测量与面片之间的正距，保留精度有界。用[实场树界 (1)](tree.md)、[精度微分 (2)](jet.md)、t16x [平面报告的密度][density]及其候选前提。全程在原格上，记 $D$ 为固定有界开方片，$X_R$ 为[树界稿](tree.md#任意划分的积分算子)的格胞常值磁密度。取 $0\le b\le M$ 为任意确定的面精度函数，允许随 $R$ 变化，$c=\sqrt b$。报告 $Y=c X_R+W$，$W$ 为独立标准白噪声。

令 $P_m$ 表 $L^2(D)$ 中第 $m$ 级二幂小方格上的平均，$Q_m=I-P_m$。定义随机算子
$$
            C_R(x,z)=\operatorname{Cov}(X_R(x),X_R(z)\mid Y).
$$
这个核没有乘 $c$。有
$$
 \boxed{\quad
     \lim_{m\to\infty}\limsup_{R\to\infty}
        \sup_{0\le b\le M} E\,\|Q_m C_R\|_{\rm op}=0 .
        \quad}                                                      \tag{1}
$$
因而若 $P_{m,c}$ 是到 $\operatorname{span}\{c{\bf1}_U:U\text{ 为第 }m\text{ 级格}\}$ 的正交投影，则对任意 $|F|\le1$ 的原格读数，写 $m_F=E[F\mid Y]$，有
$$
 \boxed{\quad
  E\|(I-P_{m,c})\nabla m_F\|_2^2\le M E\|Q_m C_R\|_{\rm op},
       \qquad \|\nabla m_F\|_2\le C_{D,M}\quad\text{处处}.
       \quad}                                                       \tag{2}
$$
这里的梯度对报告变量求导。$F$ 可以完全依赖正在被报告的那些站，也可读全部原格。

## 两个清洁小盒

后验为有限支撑实场，因各站平方确定。共同实场的二点比较和滑动幂给
$$
     0\le C_R(x,z)\le C_D(|x-z|\vee R^{-1})^{-2\beta},
               \qquad 1/2<\beta<3/4 .
$$
这个逐点界本身不控制空间振荡。固定 $d>0$，设 $|x-z|\ge d$。令 $u<d/20$，从报告中同时拿掉以这两点为心、半宽 $uR$ 的两个格盒内的站，取整时按站所属格胞整体操作。所得条件协方差写 $C_R^0$。对 $x'$ 距 $x$ 不超过 $u/8$，且 $uR$ 充分大，有
$$
 \begin{aligned}
      \|C_R(x',z)-C_R^0(x',z)\|_{L^2(\mathbb P)}
                          &\le C_{D,M,d} u^{1-\beta},\\
      |C_R^0(x',z)-C_R^0(x,z)|
                          &\le C_D u^{-2\beta}
                                 ((|x'-x|+R^{-1})/u)^\eta .
 \end{aligned}                                                       \tag{3}
$$

首式用当前的两项标签，保留其余报告，按时间 $s\in[0,1]$ 重新加回两盒中面积精度 $b$，用[后验微分 (2)](jet.md)。记加回区为 $U$。鞅项的条件二次变差率为
$$
             \int_U b(y)|\kappa_s(X_R(x'),X_R(z),X_R(y))|^2\,dy .
$$
因有一条宏观长边，[实场树界 (1)](tree.md)令其至多为 $C_{D,M,d} u^{2-2\beta}$。漂移为
$-\int_U b(y) C_{R,s}(x',y)C_{R,s}(z,y)\,dy$，绝对值同阶，一条腿离开奇点。鞅等距给首式。这里可在同一份噪声上把终点作为最后报告，或对新增报告另取一份独立布朗运动，联合律一样。

次式在两个无源盒各给出一张小固定倍半宽的内部格壁，包含相应测试点。给定盒外时两内部独立，所以条件协方差就是两份壁预测的协方差。两份预测除以 $g_R$ 后各有 $C u^{-\beta}$ 上盖。第一份预测的差由[有号清洁盒 (6)][trace]再得所示幂，这就给出 (3)。两处都先投到壁，故没有裸自旋的 $1/g_R$ 损失。

## 先去短边

任取一枚连续截断 $\chi_d$，在距离 $d$ 内为零，$2d$ 外为一，取值在 $[0,1]$。由二点行和，删掉 $(1-\chi_d)C_R$ 的算子代价至多 $C_D d^{2-2\beta}$，此界也可在左侧作任意正交投影后使用。在余下核上，按每小格的双重平均写 $\|Q_m(\chi_d C_R)\|_{\rm HS}^2$，用 (3) 同时比较该格内的两点及截断系数。取 $R\to\infty$ 的上极限，再令 $m\to\infty$，截断和 (3) 次行都消失，期望上盖只余 $C_{D,M,d}u^{2-2\beta}$。令 $u\downarrow0$，再令 $d\downarrow0$ 即得 (1)。没有对全核取 Hilbert–Schmidt 范数。

最后 $\nabla m_F=c h_F$，其中 $h_F(x)=\operatorname{Cov}(F,X_R(x)\mid Y)$。对每个单位面积二次窗 $w$，条件 Cauchy 给
$$
      |\langle w,h_F\rangle|^2\le
          \operatorname{Var}(F\mid Y)\langle w,C_R w\rangle .
$$
用 $c P_m h_F$ 近似梯度即得 (2)，因为 $\|Q_m C_R Q_m\|\le\|Q_m C_R\|$。整份梯度的上盖则用二点行和。以上只用有限信号空间，可先把每个格胞分成若干片，也可以直接取由 $c$ 乘格胞指标张成的子空间。

[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[density]: ../../20261211-ising-kac-fold/report.md
