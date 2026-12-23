# 撤掉接缝补偿后，怎样估原格四窗

原零场最近邻模型的八块分解，在周期格与自由盒都给出同一个条件图。给定四个偶块各自模去整块反号的形状，积分全部奇块，剩下四个偶块符号上的六条二体键 \(J_{ij}\)。令 \(a_i\ge0\) 为原磁窗的幅度，\(c_{ij}\) 为条件符号二点，\(r_{ij}=a_i a_jc_{ij}\)。所有形状的分布取真正的原 Ising 边缘。写 \(A=\mathbb E[(\prod a_i)k_4]\)，\(k_4\) 是条件符号的负连通四点。原模型的答案是 \(K=A-\sum_{p\mid q}\operatorname{Cov}(r_p,r_q)\)。这里 \(p,q\) 为不共端点的一对边。[条件图推导](seam-return.md#拿掉补偿后四块符号的哪一项不变)

## 拿掉一条边来估形状混合

对三个对边划分分别取一个只依赖形状的函数 \(h_{p\mid q}\)。令 \(D_{p\mid q}=r_p-r_q\)。对每一项展开方差，得严格下界

\[
\begin{aligned}
L(h)&= A-\frac12\sum_p\operatorname{Var}(r_p)
  +\sum_{p\mid q}\left[\operatorname{Cov}(D_{p\mid q},h_{p\mid q})
  -\frac12\operatorname{Var}(h_{p\mid q})\right],\\
K-L(h)&=\frac12\sum_{p\mid q}\operatorname{Var}(D_{p\mid q}-h_{p\mid q}) .
\end{aligned}
\]

在自由盒各边的均值可以不同，上式中的方差和协方差均先中心化。构造 \(h\) 时，算 \(ij\) 的二点就先删掉对边 \(k\ell\)，留下共享 \(ij\) 的两个三角形。记 \(t_{uv}=\tanh J_{uv}\)，五边图返回的幅度二点为

\[
 z_{ij}=a_i a_j\tanh\!\big[J_{ij}+\operatorname{artanh}(t_{ik}t_{jk})
                     +\operatorname{artanh}(t_{i\ell}t_{j\ell})\big].
\]

直接把 \(k,\ell\) 两个自旋各求一次和即得。若 \(c_0\) 表示五边图未经幅度加权的 \(ij\) 二点，\(d\) 表示同图的 \(k\ell\) 二点，则装回对边所补的量也有精确式。给定 \(\sigma_i\sigma_j=\pm1\)，有 \(b_\pm=\mathbb E_0(\sigma_k\sigma_\ell\mid\pm)=\tanh(J_{ik}\pm J_{jk})\tanh(J_{i\ell}\pm J_{j\ell})\)。用 \(1+t_{k\ell}\sigma_k\sigma_\ell\) 重加权可得

\[
 c_{ij}-c_0=\frac{t_{k\ell}(1-c_0^2)(b_+-b_-)}{2(1+t_{k\ell}d)}.
\]

取 \(h_{p\mid q}=b(z_p-z_q)\)，系数用独立训练样本定好。对 \(L=4,8\) 的周期格，\(L(h)/V^2\) 估为 \(0.13740\pm0.00141,0.32234\pm0.03716\)。直接丢掉形状预测即 \(h=0\) 时，两项都为负。在自由盒 \(L=4\) 估为 \(0.000435\pm0.000207\)，自由 \(L=8\) 的独立确认读数为 \(-0.00108\pm0.00367\)。这里和下段的误差都是整条采样链估出的一个标准误。[原格条件测量](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/native-sign-result.json) · [预测与独立确认](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/native-sign-lower.json)

## 只用部分条件键来上估普通四点

另一种估计直接用原二点的 Wick 配对和 \(W\) 减去普通四点的上界。已知形状时，保留三至五条边。若遗漏键的符号与大小区间已知，令它们的 \(\tanh J\) 在各自区间中变动。条件四号乘积的期望是多仿射分子与多仿射分母之比，分母在有限耦合内正。逐个坐标固定其它量后，最大值可取在一个区间端点。因此只需枚举角点。出现饱和端点时，可直接用相容的符号约束取极限。取各个合法上界中最小的一个，再乘 \(\prod a_i\)，仍然逐形状上盖普通四点。完全未知的遗漏边也可按其自旋一致模式的各条件均值取最大值。

周期 \(L=8\) 即使只保留一棵树并给遗漏键的符号，仍估得 \(K/V^2\ge0.2143\pm0.0349\)。自由 \(L=8\) 采用更细的耦合区间后约为 \(0.0052\pm0.0050\)。条件不等式是确定的，样本上的均值尚不足以证明自由盒的符号。两种方法共同暴露了大尺度难点，即偶块内部形状混合后的有效键如何分布。[条件图上界和诊断](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/sign-envelope-result.json)
