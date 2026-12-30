# 双真空四站圈的精确系数与六个磁窗

令 \(H\) 为有限零场自由铁磁图，\(G_{ij}=\langle\sigma_i\sigma_j\rangle_H\)。各连接事件均在两份独立无源随机电流的并图读取。给四个标记，把三种 Wick 配对的二点乘积记为 \(C_i\)，\(W=\sum_i C_i\)，\(u=-U_4=W-\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle_H\)。记 \(P_4\) 为四站同簇概率，\(\Gamma_4=2\sum_{i<j}C_iC_j\)。则有逐构形界
\[
 \boxed{\qquad \frac54u^2\ \le\ \Gamma_4-P_4\
                       \le\ \frac32 W u-u^2 .\qquad}                    \tag{1}
\]
特别地，每条无向 Hamilton 圈前共同的上界系数 \(2\) 最优。式 (1) 也从双真空的同簇测量给出原磁四点的双侧检验。在两点均与 \(h\) 同阶的四个分离窗上，以 \(h^4\) 归一的平均圈亏损保持正下界，当且仅当以 \(h^2\) 归一的平均磁四点亏损保持正下界。

## 四站的分簇权

对一组配对 \(ab|cd\)，记 \(C=G_{ab}G_{cd}\)，\(p=u/(2C)\)。前者在两份独立 \(ab,cd\) 有源电流中乘以 \(2p\) 即为 \(u\)。记 \(D_C\) 为双真空中两对各自接通且分属两簇的概率。对 \(K=C_a\) 在 \(a\leftrightarrow b\) 条件下取样，\(L=G_{H-K}(c,d)/G_{cd}\)，删端的磁腿置零。在 \(cd,0\) 中另取源分量 \(T\)，\(Y=G_{H-T}(a,b)/G_{ab}\)。已有的双标删除等式是 \(D_C=C^2 E L^2,\ EL=EY^2,\ EY=1-p\)。第一个式子来自余域的二点同簇率。第二个式子在 \(cd,0\) 中计 \(a,b\) 同在一枚中性簇，分别先揭源簇和先揭中性簇；最后一个式子把余域的一色换为 \(ab\) 源，读取物理分离率。由 \(0\le L,Y\le1\) 及 Jensen，
\[
 C^2(1-p)^4\le D_C\le C^2(1-p),\qquad
 E_{00}\!\left[{\bf1}_{a\leftrightarrow b}
     \big(G_{cd}-G_{H-C_a}(c,d)\big)\right]\le G_{ab}\,u .             \tag{2}
\]
后式使用 \(1-EL\le2p\)。以上等式及 (2) 是已有输入，也适用于任意删点后的自由图。零分母取未归一形式。[双标删簇等式 (2)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-loop-occupation.md) · [两对的分簇权 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/poisson-loop-contact.md)

每簇带偶数标记的概率是 \((W-u)^2=P_4+\sum_iD_{C_i}\)。代入 (2) 的上界即得 (1) 的右端。对下界，\(0\le p\le1\) 使 \((1-p)^4\ge1-4p+3p^2\)。逐项代入得 \(\sum_iD_{C_i}\ge\sum_i C_i^2-2Wu+9u^2/4\)，给出左端。四枚标记重合时 \(u=2,P_4=1,\Gamma_4=6\)，达到 \(5/4\)。对不同标记，也可将四圈上相同的 \(t=\tanh J\) 送到一逼近此常数。检验系数 \(2\) 时反而取 \(t\downarrow0\)。偶子图只有空集和整圈，两份都为空时各边另以 \(t^2\) 独立补开。故
\[
 P_4=(2t^4+4t^6-2t^8)/(1+t^4)^2 .
\]
邻边二点为 \((t+t^3)/(1+t^4)\)，对角二点为 \(2t^2/(1+t^4)\)；从而 \(P_4/\sum_{i<j}C_iC_j\to2\)。

## 六站的逐点误差

取六个不同标记，令 \(h_*=\max_{i\ne j}G_{ij}\)，\(u_I=-U_{4,H}((x_i)_{i\in I})\)。记 \(P_6\) 为六站同簇率，\(\Gamma_6=2\sum_\gamma\prod_{ij\in\gamma}G_{ij}\)，和取六个标号上的 60 个无向 Hamilton 圈。有普适常数 \(A\) 使
\[
       |P_6-\Gamma_6|\le A h_*^4 \sum_{|I|=4}u_I .                    \tag{3}
\]
这里右侧只用原六站的磁量。

令 \(S_6\) 为六自旋相关，\(W_6=\sum_\pi\prod_{ij\in\pi}G_{ij}\) 遍历 15 个完美匹配。逐点 Wick 余项界给 \(0\le W_6-S_6\le\frac32\sum_{|I|=4}u_I G_{I^c}\)，且 \(W_6\le15h_*^3\)，所以两个平方之差满足 (3) 右侧的上界。换源使 \(S_6^2\) 等于每一簇都带偶数个标记的概率。除单簇外只可能是 \(2+4\) 或 \(2+2+2\)，各有 15 种无序分割。[六点 Wick 余项，式 (6.44)](https://arxiv.org/pdf/1912.07973#page=42)

每种严格分割先揭其中预定的一对 \(ab\) 所在的簇，乘 \({\bf1}_{a\leftrightarrow b}\)，余图为 \(D=H-C_a\)。在余图读取后四站同簇或指定的两对分簇。由 (1)、(2) 可分别换成 \(\Gamma_{4,D}\) 或所选配对在 \(D\) 中的二点乘积平方，误差均至多 \(A h_*^2 u_{I,H}\)，\(I\) 是后四站。这里使用 GKS 及 \(-U_{4,D}\le -U_{4,H}\)，删去的标记视为孤点。再乘首对的概率 \(G_{ab}^2\)，成本为 \(O(h_*^4u_I)\)。对替代后每个四因子单项式，把余图的二点逐因子还原成 \(G_H\)。一项的额外成本至多
\[
 h_*^3 E[{\bf1}_{a\leftrightarrow b}(G_{ij}-G_D(i,j))]
      \le h_*^4 u_{\{a,b,i,j\}}
\]
由 (2) 即得。于是各严格分割的主项都是完整图上相应的 Wick 单项式。\(W_6^2\) 的 225 对有序匹配中，并图有三个双边的占 15 对，有一个双边加一个四圈的占 90 对，其余 120 对恰好给 \(\Gamma_6\)。扣除严格分割便得 (3)。[有符号 Ursell 对耦合的单调性](https://arxiv.org/abs/2207.12247) · [单调性证明的勘误](https://arxiv.org/abs/2611.09151)

## 六个预定体窗中的同簇质量

在[原四窗的共同尺度](vacuum-cycle.md)上取六个固定体窗 \(W_i\)，各有固定正比例边长、两两相隔至少 \(\delta R\)，且处于共同的两点比较区。用 \(N=R^3,\ \chi=\chi_R,\ h=\chi/N\)。跨窗 \(G\asymp h\)，大小 \(O(R)\) 的体窗二点行和至多 \(C\chi\)。取宽的非负光滑磁窗 \(f\)，在六窗均有固定正下界，\(d_f=-\kappa_4(M_f)/G(f,f)^2\)。在每窗独立均匀取一站，任意四窗的 \(E u_I\le C d_f h^2\)，因为逐项 \(u_I\ge0\) 且 \(G(f,f)\asymp N\chi\)。故存在依赖固定几何的 \(\epsilon>0\)，只要 \(d_f\le\epsilon\)，(3) 就给 \(E P_6\ge c h^6\)。

记 \(m_i(K)=|K\cap W_i|\)。对固定的小 \(\eta>0\)、大的 \(M<\infty\)，保留 \(\eta\chi\le m_i(K)\le M\chi\) 对六窗同时成立的簇。上式使 \(E\sum_K\prod_i m_i(K)\gtrsim\chi^6\)。某窗质量过小的期望损失至多 \(C\eta\chi^6\)，用其余五窗的五站圈上界。某窗过大的期望损失至多 \(C\chi^6/M\)，将该窗重复一次后用七站圈上界。七圈内只有这一窗可能出现一条内边，其两端的均匀平均为 \(O(h)\)。因此保留项仍有 \(c\chi^6\) 的期望。独立均匀取 \(b\in W_1\)，称 \(H_b^{(6)}\) 为其簇满足上述六窗质量条件。按另外五窗的质量上限消去五个因子，有 \(\Pr(H_b^{(6)})\ge c h\)。上界 \(Ch\) 从 \(E m_2(C_b)\le C N h^2\) 得到。

不取标也以至少 \(c\) 的概率有一枚这样的分量。若 \(Z\) 为其个数，前面的保留项给 \(EZ\gtrsim1\)。又 \(Z\le(\eta\chi)^{-2}\sum_K m_1(K)m_2(K)\)。这右端有有界二次矩；异簇两对的贡献用 (2) 上界，同簇四槽用圈上界，每窗的两个变量最多给一条内边，按窗平均后仍为 \(O(h)\)。二矩法给所述概率。[五、七站及重合标签的圈上界 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

六窗中可以预先指定远离最初四窗的磁观测窗，所需小缺口条件在假设全部磁场子列均高斯时最终成立。四窗自身的大簇供应已有无条件证明。这枚簇被清除后对远端的磁影响由[删簇响应下界](cluster-hole.md)给出。
