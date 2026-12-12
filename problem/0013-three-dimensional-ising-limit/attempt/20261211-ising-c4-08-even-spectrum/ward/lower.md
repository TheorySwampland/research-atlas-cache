# 任意联络下泄漏读数的对数下界

采用 [helicity 排除稿 (3)](../helicity/exclude.md) 中无需联合谱的范数恒等式及[径向表示](../radial.md)。令 $D$ 为单个无迹标签的平方常数，$\delta=\|d\|^2>0$，$A_0=\pi D/4$，$B=(\pi/2)\Re(d,u_t(2))$。则对某个绝对常数 $c>0$，
$$
                B\ge \frac{c\delta}{1+\log(D/\delta)} .             \tag{1}
$$
这里用 [07 的全向量式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)消去两个标签在零长度的分量。未得 $B\ge(\pi/2)\delta$。

在真长度 $\lambda$ 上写 $F=\lambda Z_1$，$c_0=\sqrt{\pi/2}\,d$，$g=(F-c_0)/\lambda=-v_1$。由尺度关系 $Z_p(\lambda)=p Z_1(p\lambda)$，$v_p(\lambda)=p v_1(p\lambda)$ 于 $p>0$，得 $F'=-v'_1$。这里 $F'$ 表长度导数，$v'_1$ 表参数导数。于是 $\|F\|^2=\|F'\|^2=A_0$，后式由显式质量波求导给出。另有 $\|\lambda F'\|^2=P$，$\|\lambda F\|^2=Y_2$。按 [02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)，$\Re\int\langle c_0,F\rangle d\lambda=2B$。

令 $G=\lambda^2 g''=\lambda F''-2F'+2g$。则 $\|G\|^2=3A_0$。确实 $G$ 是伸缩生成元的二次多项式作用于 $g=-v_1$，故可用同样交织伸缩的参考余弦、正弦表示算范数。两列上的 $g$ 都为模系数 $\sqrt{\pi D/2}$ 乘 $e^{-\lambda}$，故 $\|G\|^2=\pi D\int_0^\infty \lambda^4 e^{-2\lambda}d\lambda=3A_0$。由分部积分，
$$
 \Re\langle\lambda F,G\rangle=-P+4A_0-4B .
$$
具体 $\lambda F''$ 给 $-P+A_0$，$-2F'$ 给 $A_0$，末项给 $2A_0-4B$。各项可先在两端作对数截断，误差由 $F,\lambda F',\lambda F$ 的平方可积性去掉。于是
$$
 \|\lambda F-G\|^2=Y_2+2P-5A_0+8B=4(2B-J_0)\le4B .                 \tag{2}
$$

在 $\lambda>R\ge1$ 上，$\lambda F-G=+2c_0/\lambda$ 加上一份范数至多 $C\sqrt D e^{-R/2}$ 的误差。事实上 $g=Z_1-c_0/\lambda$，$G$ 可由 $\lambda^2 Z_1''-2c_0/\lambda$ 表示。对 $\lambda^2 Z_1$ 及 $\lambda^2 Z_1''$，由 [02 接触 (3)](../../20261211-ising-c4-02-entropy/contact.md) 和支撑比较，在每个单位长度环均有相应长度的多项式乘指数上盖。后者用 $Z_p=p Z_1(p\lambda)$，将 $\lambda$ 的 Euler 导数改作参数导数，参考长度波求导只多出固定次数的多项式。对单位环求和即得上述误差。取 $R=C_1(1+\log(D/\delta))$，绝对常数 $C_1$ 充分大，使误差至多 $\|c_0\|/\sqrt R$，代入 (2) 即得 (1)。

**缺口。** 尾界在参考输入端付 $\sqrt D$，导致对数损失。这个结果仍不足以排除非零 $d$。
