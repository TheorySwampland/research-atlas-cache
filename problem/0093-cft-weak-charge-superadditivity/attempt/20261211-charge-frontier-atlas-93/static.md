# 不用逐条识别色散关系的方差检验

本节把高斯模型中的形状方差符号降到第一矩和静态响应。另两处重要缺口是对真实基态排除隐藏的近零频权、完成[流检验](probe.md)的共点与有限窗匹配。

## 参数范围

采用[三维 $F$ 极大化](https://arxiv.org/pdf/1511.07552v1#page=6)给这个模型的物理 R 荷时，无需数值即可使 $\delta$ 的下界严格大于 $5/8$。确实，令
$$
\mathfrak F(\delta)=-3\ell(1-\delta)-\ell(2\delta-1),
\qquad \ell'(w)=-\pi w\cot(\pi w).
$$
在 $0<w<1$ 有 $\ell''(w)>0$，由 $\pi w-\sin(\pi w)\cos(\pi w)>0$ 得出。故 $\mathfrak F$ 严格凹，且
$$
\frac{\mathfrak F'(5/8)}\pi
=\frac12-\frac98(\sqrt2-1)>0,\qquad
\mathfrak F'(2/3)<0.
$$
以下检验只需 $0\le t=1-\delta\le3/8$。原先的[严格正号](fluctuation.md)无需此收紧。

## 响应界

设 $d\sigma_\ell$ 为某一实归一形状模的正谱权，频率 $\omega>0$。记 $v_\ell=\int d\sigma_\ell$，每个实球谐独立计。假设

$$
2\int\omega\,d\sigma_\ell\le1,\qquad
2\int\omega^{-1}\,d\sigma_\ell\le
\begin{cases}
(1-t)^{-1} & \ell=0,\\
(\ell(\ell+1)-t)^{-1}&\ell\ge1.
\end{cases}
\tag{1}
$$

第二个量是对坐标加入线性源时的静态正响应，要求没有另外的零频方差。对[二次型](cutoff.md)两式均取等。第一式由正则双交换子得到。对于非零球谐，给 $x$ 加静态位移并将 $P_y$ 作相同平移，固定 $(P_y-x)$，只剩弹性系数 $\ell(\ell+1)-t$。零模因 $P_y=0$ 固定，系数为 $1-t$。

由 Cauchy，

$$
\begin{aligned}
\sum_{\ell=0}^L [(2\ell+1)v_\ell-1]
\ \le\ &\frac1{2\sqrt{1-t}}-1\\
&+\sum_{\ell=1}^L
\left[\left(1-\frac{1/4+t}{(\ell+1/2)^2}\right)^{-1/2}-1\right]
<-\frac1{60}.
\end{aligned}
\tag{2}
$$

确实第一行小于 $633/1000-1$。$\ell=1$ 项小于 $177/1000$。对 $\ell\ge2$ 有 $s=(1/4+t)/(\ell+1/2)^2\le1/10$，故 $(1-s)^{-1/2}-1\le11s/20$。由凸函数中点积分比较 $\sum_{\ell\ge2}(\ell+1/2)^{-2}\le1/2$，剩余和至多 $11/64$。合并即得。该上界对任何截止成立，不要求已知谱有两个极点。

## 与能量的联系

在有限个横向模式上，精确有 $H_2(t)=H_2(0)-\frac t2\int x^2$。用 $H_2(0)$ 的最低能量作比较并减去 [式 (1) 的 $Z_L$](cutoff.md)，得到
$$
\langle H_2(t)\rangle-Z_L\ge
-\frac t2\sum_{\ell=0}^L[(2\ell+1)v_\ell-1]
>\frac t{120}
$$
对任何满足 (1) 的零均值、无漏计零频质量的旋转平均态成立。在线性响应计算中，可容许 (2) 的总误差严格小于 $1/60$。这个余量的意义是无需把每条频率匹配到任意精度。

对亲本，[因果性](causal.md)只给 (1) 第一项的软极限及三次矩的限制。[零角模投影](sum.md)控制了所需非零频权。尚无该模型全部 $\ell\ge1$ 的静态上界，也未证明上述相对能量比较自动继承到完整 CFT。
