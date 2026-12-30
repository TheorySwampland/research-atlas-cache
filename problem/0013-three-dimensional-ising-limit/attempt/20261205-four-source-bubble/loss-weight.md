# 按真实远端损失取样的根簇在什么尺度有质量

取三枚彼此宏观分离的固定站 \(a,b,c\)。在原双真空 \(P_{00}\) 中清除整枚 \(b\)-簇 \(C=C_b\)，写 \(\Delta=G(a,c)-G_{H-C}(a,c)\)。一访恒等式给 \(E_{00}\Delta=G(a,b)G(b,c)\)，故可直接按真实损失取样
\[
             dQ_{abc}=\frac{\Delta}{G(a,b)G(b,c)}\,dP_{00}.
\]
本稿用[固定幂融合的共同尺度](fusion.md)；这条选列可与逆对数证明的选列不同。二点仍服从原窗的比较 \(G\asymp h_R=\chi_R/R^3\)。对每个固定 \(0<\theta<1\)，一切 \(1\le s\le R^\theta\)，都有
\[
 \begin{split}
 E_Q |C\cap Q_s(b)|&\asymp_\theta\chi_s,\\
 Q\{|C\cap Q_s(b)|\ge c_\theta\chi_s\}&\ge c_\theta .               \tag{1}
 \end{split}
\]
常数可依赖三个远标的固定间距和形状，估计保留确定端点。这里没有要求 \(C\) 在四个宏观窗已经足够大。另一份[远窗删簇估计](remote-hole.md)针对的正是后者的原条件律。

## 以损失取样后的一访和二访

用[双标揭簇式](cycle-deficit.md)的记号，在 \(b\leftrightarrow x\) 下，\(E[G_{H-C}(a,c)/G(a,c)]=E Y^2\)，其中 \(0\le Y\le1,\ EY=1-p\)，\(p=-U_4(b,x,a,c)/(2G(b,x)G(a,c))\)。于是
\[
 \frac{G(b,x)[-U_4(b,x,a,c)]}{2 G(a,b)G(b,c)}
 \ \le Q(x\in C)\le
 \frac{G(b,x)[-U_4(b,x,a,c)]}{G(a,b)G(b,c)} .                       \tag{2}
\]
下侧取 \(Y^2\le Y\)，上侧取 \(1-Y^2\le2(1-Y)\)。当 \(|x-b|\le R^\theta\)，融合下界及另一配对的换源上界给 \(Q(x\in C)\asymp_\theta G(b,x)\)。这比普通双真空的一访 \(G(b,x)^2\) 多了一条逆二点因子。求和给 (1) 的均值。

为控制这个均值的取样代价，下面给出带同一损失的多点访问界。许多 \(x_i\) 可以重合。写 \(y_1,\dots,y_{m+1}\) 为 \(b,x_1,\ldots,x_m\)，有
\[
 E_{00}\!\left[\Delta\prod_{i=1}^m {\bf1}_{x_i\in C}\right]
 \le \frac{d_{m+2}}{2^{m+1}}
 E_\pi\left[G(a,y_{\pi(1)})\prod_{j=1}^{m}
 G(y_{\pi(j)},y_{\pi(j+1)})\,G(y_{\pi(m+1)},c)\right],              \tag{3}
\]
其中 \(\pi\) 为均匀排列，\(d_j=|(\log\cosh)^{(2j)}(0)|\)。

在有限图用精确的有场公式 \(\langle\sigma_b;\sigma_b\rangle_t=E_{00}\exp(2\phi_C(t))\)。这里 \(\phi_C=\log[Z_{H-C}(t)/Z_{H-C}(0)]-\log[Z_H(t)/Z_H(0)]\)；被删站不带场。对形式标签 \(a,c,x_1,x_1,\ldots,x_m,x_m\) 作场微分后取零场。偶数阶 Ursell 的交错符号和耦合单调性保证指数分块在乘共同符号后全部非负。保留将 \(a,c\) 配成一块、每对 \(x_i,x_i\) 各自成块的那项，用 \(-\partial_{ac}\phi_C=\Delta,\ -\partial_{x_i}^2\phi_C={\bf1}_{x_i\in C}\)。于是左侧乘 \(2^{m+1}\) 至多为
\(\left|U_{2m+4}(a,c,b,b,x_1,x_1,\dots,x_m,x_m)\right|\)。
以 \(a,c\) 为仅出现一次的两端，每个其它站的重复槽配一条形式边，应用有标访问链证明中的连通分拆：在连接两端的 Euler 迹上选同一高阶因子的两次出入槽，分成两枚低阶因子后关联图保持连通。直至所有因子为二点，每项就是按某个排列串起 \(b,x_1,\ldots,x_m\) 的磁链。分拆的系数和是 \(d_{m+2}\)，在单个无偏自旋上递推取等；重编号平均即得 (3)。这是对累积量的上界，可在其中保留一块真正非对角的损失。[有场删簇式与连通分拆证明，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md) · [有符号 Ursell 的耦合单调性](https://arxiv.org/abs/2207.12247) · [勘误](https://arxiv.org/abs/2611.09151)

当 \(x_i\in Q_s(b)\) 且 \(s\le\delta R\) 足够远离两个外端，(3) 的两条外腿至多 \(C h_R\)，除以 \(G(a,b)G(b,c)\asymp h_R^2\) 正好消去。从内链的固定站 \(b\) 向两边求和，每一步支付 \(C\chi_s\)，使用 \(\chi_{2s}\le C\chi_s\)。因此
\[
          \big\|\,|C\cap Q_s(b)|\,\big\|_{L^m(Q)}
                         \le C m^2\chi_s\qquad(m\ge1).               \tag{4}
\]
取 \(m=2\) 并用 Paley–Zygmund，得 (1)。这些尺度可在同一份记录上同时读取：在任意预定的非空有限半径表 \(s_j\le R^\theta\) 中，达到 (1) 质量门槛的比例有期望至少 \(c_\theta\)。该比例至多一，所以以至少 \(c_\theta/2\) 的概率，会有至少 \(c_\theta/2\) 比例的半径达标；表长可以随 \(R\) 增长。在剩余边际 \(\chi_s=s^{3/2+o(1)}\) 上，对任意两个固定幂 \(0<\theta<\theta'<1\)，还有
\[
 Q\{|C\cap (Q_{R^{\theta'}}(b)\setminus Q_{R^\theta}(b))|
                 \ge c_{\theta'}\chi_{\lfloor R^{\theta'}\rfloor}\}
                        \ge c_{\theta'} .                            \tag{5}
\]
整数半径向下取整。由 \(\chi_{R^\theta}=o(\chi_{R^{\theta'}})\)，去掉内球后均值仍有常数份额，二次矩继承 (4)。所有有限端和观察半径先固定，自由耗尽后的根簇事件可用远盒截断；在此边际越过远盒面的概率由面上 \(\sum G(b,z)^2\to0\) 控制。

在普通双真空中也可逐个外端给出损失的下分位。记 (5) 的事件为 \(E\)，\(s=\lfloor R^{\theta'}\rfloor,\ L=G(a,b)G(b,c)\)。普通一访平方律给 \(P_{00}(E)\le C B_s/\chi_s\)。故以足够小的 \(c\) 截去 \(\Delta<c L\chi_s/B_s\) 时，至多损失 \(Q(E)\) 的一半。从 \(dQ/dP_{00}=\Delta/L\le G(a,c)/L\lesssim 1/h_R\) 换回原律，得到
\[
 P_{00}\{E,\ \Delta/G(a,c)\ge c h_R\chi_s/B_s\}\ge c' h_R.         \tag{5a}
\]
在平方边际，对任意 \(\varepsilon>0\)，取 \(\theta'<1\) 充分接近一，(5a) 的相对损失至少为 \(R^{-\varepsilon}\)。对每组固定宏观端点都有这个概率下界；保证的簇质量位于 \(b\) 周围的介观环。还能保持同一事件两磁端至整簇的距离至少 \(R^\lambda\)，任意 \(0<\lambda<3/4\)。例如，簇若接近 \(a\)，必穿过以 \(a\) 为心的 \(R^\lambda\) 盒面。其每个站 \(z\) 有 \(Q(z\in C)\le G(a,c)G(b,z)^2/L\le Ch_R\)，故在 \(Q\) 下这一例外只有 \(O(R^{2\lambda}h_R)=o(1)\)。对 \(c\) 同样处理，再作上述换回即可。

## 根附近实际积累的泡图质量

定义 \(X_s=\sum_{x\in Q_s(b)}G(b,x){\bf1}_{x\in C}\)，\(B_s=\sum_{Q_s}G(0,x)^2\)。在 (1) 的尺度范围，(2) 给 \(E_Q X_s\asymp_\theta B_s\)；(3) 给 \(E_Q X_s^2\le C B_{2s}^2\le C'B_s^2\)。确实，内链中 \(b\) 在中间时，两方向分别付 \(B_s\)；\(b\) 在一端时，一次 Cauchy 将 \(\sum_yG(x,y)G(b,y)\) 上盖为 \(B_{2s}\)，另一和是 \(B_s\)。因此
\[
                      Q(X_s\ge c_\theta B_s)\ge c_\theta .           \tag{6}
\]
普通取样下 \(E_{00}X_s=\sum_{Q_s(b)}G(b,x)^3=O(1)\) 在平方边际对 \(s\) 一致成立。真实远端损失的权重因而可以选出在介观距离积累 \(B_s\) 势的根簇。式 (5)–(6) 量化了在固定正比例距离以前，哪些稀有记录已经承担了这份磁响应。

对固定宏观窗的原四点还可直接读取 \(Q\) 的概率质量。在 \(W_1,W_5,W_6\) 独立取 \(b,a,c\)，其中 \(b\) 均匀，\(a,c\) 按各磁源的正站权。用 \(G(a,b)G(b,c)\) 再对端点作偏置，并按 \(Q_{abc}\) 抽 \(C\)，所得联合概率记为 \(\bar Q\)。依定义
\[
 \bar Q(H_b)=\frac{E_{b,00}[{\bf1}_{H_b}\{G(f,g)-G_{H-C_b}(f,g)\}]}
                   {E_b[G(f,b)G(b,g)]}.
\]
在[远窗删簇定理](remote-hole.md)的尺度上，分子至少 \(c h_R G(f,g)e_R\)，而分母与 \(h_R G(f,g)\) 同阶，故 \(\bar Q(H_b)\ge c e_R\)。由 (2) 的上侧和 \(H_b\) 上 \(W_3\) 的质量门槛，同一概率至多是[远窗四点式 (6)](remote-hole.md)左端的常数倍。这里的比较对任一可用尺度成立，只应用 (5) 的介观质量下界时才采用融合选列。
