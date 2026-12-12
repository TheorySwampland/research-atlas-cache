# 保留真实剪切方向的反射投影

ising-02，Lacia。模型和候选前提取[零自旋稿](scalar.md)，另用[接触和式 (1)](../sum.md)及[逐切线消元 (1)](../balance/vector.md)。特别 $Cd=0$，$\|d\|=1$，有限的真实剪切谱常数 $D$ 按此重标。不要求 $Cv_1\in L^2$，也不要求 $A,C$ 强对易。

## 结论

在 $m=\tan(\theta/2)$，$0<\theta<\pi$ 令 $G(m)=(1+m^2)\langle e,N_1(m)\rangle$，$\mathbf E$ 表 $d\theta/\pi$ 的平均。记
$$
     q=1/D,\qquad a=\|\mathbf1_{\{S=0\}}e\|^2,\qquad
     G_j=\mathbf E(G\cos(j\theta)),\qquad r_*=1-8/\pi^2.
$$
则
$$
 \boxed{\begin{aligned}
     & \frac{1+q-2q^2}{3-6q}\le a\le 1-q,\\
     & \sum_{j\ge1}\big(G_j-q\mathbf1_{j\in\{1,2\}}\big)^2
                                           \le1-4q,\\
     & q\le r_*-2+\sqrt{5-4r_*}<\tfrac14 .
 \end{aligned}}                                                      \tag{1}
$$
最后一行特别要求 $D>4$。这里的 $D$ 是单个剪切偏振的谱系数，未归一时换成 $D/\|d\|^2$。

## 三个正反射方向

下文在 $d\theta/\pi=h\,dm/B$ 下作向量配对，$h=(1+m^2)^{-1}$，$B=\pi/2$。沿用[零自旋稿](scalar.md#角区间上的正交)的 $R=R_1(m)$、$u=h^{-1}RN_1$、$\Pi_+=(I+R)/2$。有
$$
       \|\Pi_+u\|^2=3/2,\qquad
           \langle e,\Pi_+u\rangle=1,\qquad
                 2\langle e,\Pi_+u\rangle_m=1+G .
$$
最后一式下标 $m$ 表逐质量，前两式已经积分。

记 $t,w$ 为 $J_t,J_w$ 在质量平凡化中的常方向，则 $t,w$ 彼此正交、模平方均为 $D$，$\langle e,t\rangle=1,\ \langle e,w\rangle=0$。记
$$
     c=2v_1-t=\cos\theta\,t-\sin\theta\,w,\qquad
                f=e-qt .
$$
由正二自旋行 $w_+=i t_+$ 及负行反号，$R c=c$，$\Pi_+t=\cos\theta\, c$，$\Pi_-t=2v'_1$，其中 $\Pi_-=(I-R)/2$。按接触和式，
$$
     \langle t,Ru\rangle=1,\qquad
     \langle v_1,Ru\rangle=1,\qquad
      \langle v'_1,Ru\rangle=0 .
$$
第一式为 $\langle Z,N_1\rangle/B$，次式用 $Z_1=Z-v_1$，末式用第二极点消元。接触和式按实部给出的值在这里是完整配对，由两反射的复合实结构保证。故
$$
   \langle c,\Pi_+u\rangle=1,\quad
   \langle\Pi_+t,\Pi_+u\rangle=1,\quad
   \langle\Pi_+ f,\Pi_+u\rangle=1-q .
$$
三份第一槽相互正交，前两项因余弦均值为零，第三项逐点与这一整个剪切平面垂直。平方范数分别为 $D,D/2,(1+a-q)/2$，其中 $\|f\|^2=1-q$ 且 $a\le1-q$。Bessel 不等式给
$$
       \tfrac32\ \ge\ 3q+\frac{2(1-q)^2}{1+a-q}
                     \ \ge\ 1+2q.                                 \tag{2}
$$
由 $a>1/3$ 知 $q<1$。于是 $q\le1/4$，并可解出 (1) 首行。

## 一个余向量

直接扣除三个方向，定义
$$
       W=\Pi_+u-f-q(1+2\cos\theta)c .
$$
这里保留整个 $f$。上节的范数与内积给
$$
    \|W\|^2=\tfrac12-2q,\qquad
    2\langle e,W\rangle_m=G-1-2q(\cos\theta+\cos(2\theta)).
$$
对后一式用 $\|e\|=1$ 和余弦 Parseval，注意 $\mathbf E G=1$，得 (1) 次行。

## 第二个余弦系数

取 $X=|y|$，$y$ 服从 $\rho(dy)=\langle d,\nu(dy)d\rangle$，以 $\mathbb E$ 表该积分。由[径向约化与归一](../../20261211-ising-c4-08-even-spectrum/crest/energy.md)有 $\mathbb E X=2/\pi,\ \mathbb E X^2=1$。记 $n=hG$。因 $1-\cos(2\theta)=8m^2h^2$，
$$
   1-G_2=\frac4B\int_0^\infty 2m^2 h^2 n(m)\,dm
           =4\mathbb E\frac{X^2}{1+X^2} .
$$
后一步直接取三半阶变换。由[接触长度式 (3)](../contact.md)及约化，$2m^2 h^2$ 为 $v'_1$ 在 $e$ 上的系数，变回长度是 $\sqrt{\pi/2}\,\lambda e^{-\lambda}$，而 $n$ 对应 $\sqrt{\pi/2}\,(1-\mathbb E\cos(\lambda X))/\lambda$。这给出所写积分。Cauchy 给 $\mathbb E[X^2/(1+X^2)]\ge(\mathbb E X)^2/(1+\mathbb E X^2)=2/\pi^2$。所以 $G_2\le r_*<1/4$，由 (1) 次行 $1-4q\ge(q-r_*)_+^2$，解出末行。

**状态。** 剪切谱可以有额外贡献。本页给出非零 $d$ 所需的谱下界，未取得不相容的谱上界。
