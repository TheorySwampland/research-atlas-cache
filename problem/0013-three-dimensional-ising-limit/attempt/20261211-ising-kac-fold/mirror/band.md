# 位置余量在对应物理时间的谱带上有正质量

采用[位移配对 (1)–(4)](motion.md)、[响应偏移 (1)–(3)](../generator/offset.md)、[位置损失 (1)–(7)](../generator/loss.md)及各自输入。仍在任一实际磁场切线上，不假设尺度律。以 $K$ 表标记生成元，$g(t)$ 是物理距离 $t$ 的磁二点平方根。这里不是在估算物理磁场本身的质量谱。

## 结论

固定任意非零实窗 $f\in C_c^\infty(\mathbb R^2)$，置 $Z_i(t)=Z_i u_t(f)$。存在 $0<a<b<\infty$ 及 $c,C>0$，使对充分小 $t>0$ 一致有
$$
 \begin{split}
     c\,t^3g(t)^2
       &\le\sum_{i=1}^2\big\|\mathbf1_{[a/t,b/t]}(K) Z_i(t)\big\|^2
          \le\sum_{i=1}^2\|Z_i(t)\|^2\le C t^3g(t)^2,\\
     c\,t^2g(t)^2
       &\le\sum_{i=1}^2\mathfrak h(Z_i(t),Z_i(t))\le C t^2g(t)^2.
 \end{split}                                                       \tag{1}
$$
因此[位移配对 (1)](motion.md)同一磁窗取两侧时，第一式的余项在 $h=t$ 仍有固定比例，且与 $h=0$ 相比也损失了固定比例。此结论在有尺度律的情形同样要求，不能用余量非零本身排除尺度律。

## 参考转换与单位

将标记参考 $H$ 换成另一正磁平均 $H'$，设 $q=b_{H'}$，逐面有一致正上下界。记新记号带撇，则
$$
    M'=q^2 M,\quad D'_y u=q(y)^{-1}D_y u,\quad
      k'(y,z)=k(y,z)/(q(y)q(z)).
$$
乘 $q$ 给新到旧的酉变换，标记型也由此共轭。实数代数测试 $v$ 上，由[联合入域](domain.md)及 $Kq=b_{AH'}$，
$$
 \begin{aligned}
 \mathfrak h(qv,qv)
    &=\langle K q,q v^2\rangle
       +E\iint q(y)^2 |D_z v_y|^2\,M(dy)M(dz)\\
    &\quad+ E\iint k(y,z)q(y)q(z)|v_y-v_z|^2 M(dy)M(dz).
 \end{aligned}
$$
右侧恰为新型。固定 $v$ 的乘法用有界型逼近，逆向交换参考给满射。故 $Y_i$、闭梯度投影和标记半群都可以在适合本地估计的参考下使用。

取 $Z=X(t\,\cdot)/g(t)$，用它的物理长度一为单位，写 $N=1/t$，$f_N(x)=f(x/N)$。物理 $A$ 在此变为 $tA$。同一个预测读数的能量测度在位置换元后乘 $t$，由 05 的[局部能量](../../20261211-ising-c4-05/energy/normal.md)或[平方标定](../../20261211-ising-c4-05/energy/square.md)的比例式。用同一参考时各预测比值不变，$k$ 不变。故标记 $K$ 亦变为 $tK$，见联合型两项的换元。相应的酉识别把原 $D$ 送到新 $D$ 的 $t^{-1/2}$ 倍，把原 $Y_i$ 送到新 $Y_i$ 的 $t$ 倍。磁窗本身给 $t^2 g(t)$，所以原来的 $Z_i(t)$ 对应于
$$
                   t^{5/2}g(t) Z_i u_1(f_N)
$$
在新单位下的向量。以下只需在任意 $g(1)=1$ 的实际切线上得范数平方和能量的 $C N^2$ 上盖、以及谱带 $[a,b]$ 的 $cN^2$ 下盖。

## 能量上盖

在当前单位设 $u^x$ 为位置 $x$、高度一的一枚磁点预测。可用正高度小壳的有界代表。以下对 $x$ 的积分先在紧集作，混合条件核以同一固定参考 $H$ 表示。由[全平面尾 (1)][tail]用于平移至 $x$ 的参考，
$$
    \frac{E[|c_{u^x}(y,z)|^2 M(dy)M(dz)]}{dy\,dz}
       \le C
       \begin{cases}
             R^{-6}d^{-3},&d<c_0 R,\\
             R^{-6}S^{-3},&d\ge c_0 R ,
       \end{cases}                                                 \tag{2}
$$
其中 $d=|y-z|$，$R=1+\max(|x-y|,|x-z|)$，$S=1+\min(|x-y|,|x-z|)$。换参考不改左式的测度。记右侧的平方根为 $P_d(x-y)$，暂略去方向。它在 $x$ 上的一次范数至多
$$
           C\begin{cases} d^{-3/2},&d\le1,\\ d^{-5/2},&d>1.\end{cases}
$$
大 $d$ 的近端区用 $d^{-3}\int_0^{C d}r(1+r)^{-3/2}dr$，远端区用 $d^{-3/2}\int_{c d}^\infty r^{-2}dr$。在 (2) 的点对上对 $x$ 作二次空间三角不等式，可理解为将 $E M M$ 按位置对分解，先用点对上二次 Cauchy 再积分。固定 $z-y$ 后关于 $y$ 用卷积上盖得
$$
     \sum_i\mathfrak h(Z_i u_1(f_N),Z_i u_1(f_N))
       \le C\|f_N\|_2^2
              \int_0^\infty d^3\|P_d\|_1^2\,dd
       \le C_f N^2 .                                                \tag{3}
$$
首式用[位移配对 (1)](motion.md)。磁点插入对高度一有共同小壳代表时，积分等式也可先对有界窗分成小片，用清洁壳替换和核的分离极限，最后由 (2) 撤去截断。


## 低频的幂次排除

事实上取 $\theta=(\alpha-1/2)^2/(\alpha+1/2)>0$，$\alpha$ 为严格滑动下幂。对每个 $0<\lambda\le1$，在任意物理单位均有
$$
 \boxed{\quad
 \|\mathbf1_{[0,\lambda/t]}(K) Z_i(t)\|
             \le C \lambda^\theta t^{3/2}g(t)\,\|f\|_{L^2(d^2x)} .
 \quad}                                                            \tag{4}
$$
这一侧只需保正性、交织和[响应偏移稿的单档上盖](../generator/offset.md)，不要求先有位置损失下界。

在高度 $t$ 写 $B_t^x=D u_{X(x,t)}$，它逐记录非负。由 (1) 中 $Z_i$ 的定义，其向量是
$$
                 \int (y_i-x_i) f(x)B_t^x(y)\,d^2x
$$
投到闭梯度张成的正交补，因为被减的项是 $D P_t\xi(x_i f)$。投影与 $S_h$ 对易。取 $h\ge t$，$L\ge1$，在半径 $Lt$ 截开。内段先以绝对值作逐点上盖，再用标记半群保正，
$$
 \big\| S_h\int_{|x-y|\le Lt}
                    (y_i-x_i) f(x)B_t^x(y)\,d^2x\big\|
       \le L t\,\|D P_{t+h}\xi(|f|)\|
       \le C L t\sqrt{t+h}\,g(t+h)\,\|f\|_2 .
$$
首式用 $S_hD=DP_h$。第二式由[刚体总量 (1)][bridge]，高度和为 $T$ 时水平核为 $-T (g^2)'(r)/r$，$r=\sqrt{|x-z|^2+T^2}$。对水平位移的总积分恰为 $2\pi T g(T)^2$，再用卷积得到。绝对窗可由非负光滑窗逼近。

余下各档直接用压缩性，再由[位置余量 (6) 及其分档证明](../generator/loss.md)，
$$
              C t \sum_{d=Lt,2Lt,\ldots}\sqrt d\,g(d)\|f\|_2
                   \le C t^{3/2}g(t)L^{1/2-\alpha}\|f\|_2 .
$$
合并得
$$
       \|S_h Z_i(t)\|\le C t^{3/2}g(t)\|f\|_2
                 [L(t/h)^{\alpha-1/2}+ L^{1/2-\alpha}] .
$$
以 $L=(h/t)^{(\alpha-1/2)/(\alpha+1/2)}$ 平衡，再取 $h=t/\lambda$，由谱演算得 (4)。

## 合并两端

由[位置余量 (4)](../generator/loss.md)及[严格偏移 (1)](../generator/offset.md)，
$$
         \sum_i\|Z_i(t)\|^2
             = j_X(t)\|f\|_2^2+O_f(t^{5/2}g(t)),\qquad
                  j_X(t)\asymp t^3g(t)^2 .
$$
误差相对趋零因 $\sqrt t\,g(t)\to\infty$。用 (4) 选择小 $a$，低频至多占总量四分之一。由 (3) 换元和谱演算，高于 $b/t$ 的质量至多 $C_f t^3g(t)^2/b$，取大 $b$ 后也至多占四分之一。这证明 (1)，能量下盖只须用中间谱带。以上还给出对 $-2\theta<\eta\le1$ 的双侧估计
$$
         \sum_i\|K^{\eta/2} Z_i(t)\|^2
                          \asymp_{\eta,f}t^{3-\eta}g(t)^2.          \tag{5}
$$
负幂直接逐档用 (4)，零原子也已排除。由此可在标记演化中定量丢弃远长于 $t$ 的时间。没有得到能判定各切线具有尺度律的精确常数。

[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[bridge]: ../../20261211-ising-c4-07-radial-comparison/shell/bridge.md
