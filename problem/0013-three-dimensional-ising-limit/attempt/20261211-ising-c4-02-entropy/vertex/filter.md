# 大读数在准线性的质量窗内仍有普通范数

Lacia，ising-max-02。本页为抽象引理。用[局部化稿第一节](../glancing/local.md)（Git blob 63dacfb7f44b）的有限传播证明，那里另用的标量约化假设与本页无关。

## 结论

$M\ge0$ 自伴，$F_v$ 是一族普通复乘子，$v\ge2$，$\|F_v\|\le1$。设 $\cos(tM)$ 对 $|F_v|$ 的谱传递距离至多 $C v |t|$，且
$$
                  \|[\cos(tM),F_v]\|\le C v|t| .
$$
例如在[质量型 (1)](../review/internal.md)和[链式](../review/rank.md#光滑函数的链式法则)下，$F_v=G(f e^{ivx})$，$f$ 固定光滑紧支，$\|f\|_\infty\le1$，符合要求。实部、虚部及模的二次梯度都有 $C_f^2 v^2$ 上界，模可用 $(|F_v|^2+\epsilon^2)^{1/2}$ 一致逼近。对前三个实乘子各用相位共轭和热流的加权范数导数，再用[热核到余弦](../loss/threshold.md#热核给内部测试)（e1f1b28661fd），得到上述传递。实部和虚部的谱轴各按传递宽度等分，余弦的格矩阵只余至多五条对角，减格中心的误差至多一格，故也有对易子式。

给定常数 $b>0,\ k<\infty$，普通向量 $u=u_v$ 满足
$$
    \|u\|+\|Mu\|\le C,\qquad
    m_v=\|\mathbf1_{|F_v|>b}u\|\ge c v^{-k}.
$$
设 $w=w_v$ 是普通向量，$\|w\|\le C$ 且
$\mathbf1_{|F_v|>b/4}w=\mathbf1_{|F_v|>b/4}F_v u$。写
$\ell(v)=\log(2+v)\log\log(10+v)$。则有 $C_1,c_1>0$ 使
$$
   \boxed{\qquad
          \|\mathbf1_{M\le C_1 v\ell(v)}w\|\ge c_1 m_v .
           \qquad}                                                  \tag{1}
$$
若 $k\ge1$，要求另有 $\|\mathbf1_{|F_v|>b/2}(1-\cos(tM))u\|\le C_N |t|^N$（任一 $N>k$）或在该带上 $\cos(tM)u=\cosh(st)u$ 对小 $|t|$ 成立，$s$ 有界。应用只需 $k<1$。不要求这些大读数事件在相邻尺度加倍。

## 自选阈值

缩小 $b$ 可设 $0<b<1$（仍以原 $m_v$ 给下界）。记
$$
          p(t)=\|\mathbf1_{|F_v|>t}u\|,\qquad D=C_2\log(2+v).
$$
在 $-\infty<t\le b$ 取 $p(t)e^{Dt}$ 达到上确界一半以上的一点 $t_0$。固定 $C_2$ 足够大，比较 $t=b$ 和 $t\le b/2$，则对大 $v$ 有
$$
             t_0>b/2,\quad p(t_0)\ge m_v/2,\quad
             p(t_0-r)\le2 e^{Dr} p(t_0)\quad(r\ge0).               \tag{2}
$$
记 $P=\mathbf1_{|F_v|>t_0}$。若 $C v|t|<b/4$，传递性允许在 $P\cos(tM) w$ 中将 $w$ 换为 $F_v u$，并在对易子右侧只留模大于 $t_0-Cv|t|$ 的部分。可将 $C$ 取得严格大于传递常数以免端点问题。于是
$$
  \|P(\cos(tM)-1)w\|
       \le 2Cv|t| e^{CDv|t|}p(t_0)
                  +\|P F_v(\cos(tM)-1)u\| .                         \tag{3}
$$
末项至多 $C|t|$，或用上面两种另加条件时的 $C_N|t|^N$、$Ct^2p(t_0)$。大时间一律用普通范数上界。

## 有限频带的卷积

设 $A=C_3 D$，$C_3$ 将足够大。令 $2^n\in[A,2A)$，
$$
     k_n(x)=\prod_{j=0}^n\operatorname{sinc}(2^{-j}x)^{2^{j+1}},
                   \qquad\operatorname{sinc}x=\sin(x)/x .
$$
其积分在固定正数间，下盖用小固定邻域及 $\sum 2^{-j}<\infty$。在 $1\le |x|\le 2^n$ 取一档使 $2^{-j}|x|\in[1,2]$，故 $k_n(x)\le e^{-c|x|}$。超过 $2^n$ 时最后一档一半的幂给 $e^{-c2^n}$，其余一半给 $(2^n/|x|)^{2^n}$。因而对于任意固定 $0<c_0<1$，
$$
           \int_{|x|>c_0 A} k_n(x)dx\le C_{c_0}e^{-c'_{c_0}A}.
$$
用归一后的 $k_n(x)dx$ 平均 $\cos(xM/(Av))$，结果 $B$ 为收缩，谱支在 $M\le 2(n+1)Av$，因为每枚 sinc 是紧支均匀概率的 Fourier 变换。

取 $c_0$ 足够小，在 $|x|\le c_0A$ 上将 $t=x/(Av)$ 代入 (3)。由于 $CD/A=C/C_3$ 可取小于 $c/2$，首项的平均至多 $C p(t_0)/A$。末项平均为 $o(p(t_0))$，用 $m_v\gtrsim v^{-k}$。尾部取 $C_3$ 再大使其代价也是 $o(p(t_0))$。于是
$$
      \|Bw\|\ge\|Pw\|-o(p(t_0))
                          \ge(b/2-o(1)) p(t_0).
$$
由 (2) 得 (1)。以上结论只需 $v$ 充分大。没有以高阶谱尾的多项式界代替任何一个小概率事件上的范数。
