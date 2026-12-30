# 双真空四站同簇的 Hamilton 圈下界

在任意有限零场铁磁 Ising 图中，用 \(G_{ij}=\langle\sigma_i\sigma_j\rangle\)，\(P_{00}\) 表示两份独立无源整数电流并图的律。对四个标记 \(a,b,c,d\)，令 \(C_1,C_2,C_3\) 为三种 Wick 配对的两点乘积。则
\[
 \boxed{\quad P_{00}(a,b,c,d\text{ 同簇})
             \ \ge\ \max_{i<j}C_i C_j .\quad}                         \tag{1}
\]
右边是三条无向 Hamilton 圈中最大的二点乘积，常数 \(1\) 在自由树上可达到。结合仓内已有的圈上界，四站同簇率与这个最大值上下同阶，常数独立于点的位置、耦合和图的大小。以下下界没有假设四阶累积量小。[四站 Hamilton 圈上界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-magnetic-angle.md) · [此前带四点缺口条件的下界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

## 先扣除两簇各接一对的权重

先取不同标记，令 \(A=\{a,b,c,d\}\)，\(V=\{a,b\}, U=\{c,d\}\)，\(C=G_{ab}G_{cd}\)，\(G_4=\langle\sigma_A\rangle\)，\(W=\sum_i C_i,\ u=W-G_4\)。记 \(D_C\) 为在双真空中 \(V,U\) 各自接通且分属两簇的概率。记 \(C_a\) 为含 \(a\) 的双真空分量，\(D=H-C_a\)，端点被删时二点读零。揭去整簇并用 GKS，得
\[
 \begin{aligned}
 D_C&=E_{00}[\mathbf1_{\{b\in C_a\}}G_D(c,d)^2]\\
    &\le G_{cd} E_{00}[\mathbf1_{\{b\in C_a\}}G_D(c,d)]\\
    &=G_{cd}^2\,P^{cd,0}(a\leftrightarrow b,\ V\nleftrightarrow U).
 \end{aligned}
\]
最后一步只在余图一色加 \(cd\) 源。再在 \(a,b\) 换源，右侧等于 \(C G_4 P^{A,ab}(V\nleftrightarrow U)\)。在 \(A,ab\) 的并图中 \(ab\) 本来就接通。Duminil-Copin–Lis–Qian 的源单调性适用于任意另一色源集，给
\(P^{A,ab}(V\nleftrightarrow U)\le P^{A,0}(V\nleftrightarrow U)\)，因为所去掉的两源都属于 \(V\)。在 \(A,0\) 中，这个分离事件只能是 \(ab|cd\) 配对。换源给 \(G_4 P^{A,0}(a\leftrightarrow b)=C\)，以及 \(G_4 P^{A,0}(\text{四端同通})=u/2\)。因此
\[
                         D_C\le C(C-u/2).                              \tag{2}
\]
上述最后两个等式也可从任一配对的 \(u=2C P^{ab,cd}(\text{四端同通})\) 直接得到。[源单调性，Lemma 3.3，PDF 第 17 页](https://arxiv.org/pdf/2107.12880#page=17)

双真空中每簇携带偶数个 \(A\) 标记的概率为 \(G_4^2\)，由在该事件上把两份真空换为 \(A,A\) 得到。这样的图由四站同簇和三种分簇情形不交组成。故 (2) 给
\[
 P_{00}(\text{四站同簇})\ge 2\sum_{i<j} C_i C_j-\tfrac32 W u+u^2.
\]
将三个 \(C_i\) 降序排列，四点换源使 \(0\le u\le2C_3\)。右侧在这段区间递减，因 \(4C_3\le 3W/2\)。代入 \(u=2C_3\) 得 \(C_1C_2+(C_1-C_3)(C_2-C_3)\)，这就证明 (1)。零配分扇区可从严格正耦合的连通图取极限。对重合的物理站，可为每个标记接一枚不同的叶，把叶边耦合送到无穷；叶边在双真空中独立以 \(\tanh^2 J\) 开通，原宿主真空边际保持不变。自由树上全部边具有这个独立开率，四站同簇率恰为最小连通子树的开通概率。沿树的平面轮廓依次读出四站，一条 Hamilton 圈在该子树的每条边上恰往返一次，达到等号（有内部标记时可先接标记叶）。

在四点周期圈、各边 \(\tanh J=3/5\) 上，直接枚举得到同簇率 \(40257/124609\)，最大圈乘积为 \((65025/124609)^2\)。可先按高温奇边集取两份独立偶子图；在它们均未占用的每条边，再独立以 \(\tanh^2 J\) 补开，即得双真空支撑。此例可核对同簇与分簇的归一。

## 两个配对机会的真实二访

令 \(I_{ab}=\mathbf1_{\{a\leftrightarrow b\}}\)。对指定配对 \(C_0=G_{ab}G_{cd}\)，真实 \(E_{00} I_{ab}I_{cd}\) 与
\[
                   C_0^2+\sum_{i<j} C_i C_j                            \tag{3}
\]
以普适常数可比。上侧是异簇贡献 \(\le C_0^2\) 和已有四站圈上界。下侧的所有圈已由 (1) 支付。实际上双真空中**任意两项这样的连接事件正相关**，即 \(E I_{ab}I_{cd}\ge C_0^2=E I_{ab}\,E I_{cd}\)。记另外两种配对为 \(C_1,C_2\)，置 \(v=u/2\)，\(x_i=C_i-v\ge0\)。总偶事件扣掉另外两项分簇，按 (2)，
\[
 E I_{ab}I_{cd}-C_0^2
 \ge G_4^2-C_1(C_1-v)-C_2(C_2-v)-C_0^2
 =v(x_1+x_2)+2(x_0x_1+x_0x_2+x_1x_2)\ge0 .
\]
这里的正相关只对两项指定的二站连接事件断言。在树上，两对端点间的唯一路径若无共边，协方差恰为零。

## 一次真空清除的平方损失由原四源支付

令 \(D=H-C_b\)（现在清除 \(b\) 的双真空分量），\(\Delta_c=G(a,c)-G_D(a,c)\)。则
\[
          0\le E_{00}[\Delta_c\Delta_d]
                    \le G(a,b)\,\frac{-U(a,b,c,d)}2.                 \tag{4}
\]
为看清这一项来自何处，置 \(C_0=G_{ab}G_{cd}\)，另两 Wick 项为 \(C_1,C_2\)。在 \(cd,0\) 样本中，称源分量为 \(K\)。前证的一次换源及源单调性已给 \(G_{cd}P^{cd,0}(a\leftrightarrow b,\ V\nleftrightarrow U)\le G_{ab}(C_0-u/2)\)。另一方面 \(G_{cd}P^{cd,0}(a\leftrightarrow b)=G_{ab}G_4\)。两式相减得
\(G_{cd}P^{cd,0}(a,b\in K)\ge G_{ab}(C_1+C_2-u/2)\)。[同一余图的精确二访式](capacity.md) 给 \(G_{cd}P^{cd,0}(a,b\in K)=G(a,c)G(a,d)-E[G_D(a,c)G_D(a,d)]\)，而 \(E\Delta_c=G_{ab}G(b,c)\)。展开乘积便得 (4)。它控制了真实二访与两种访问顺序之和之间的正差额。

对非负窗 \(f\)，令 \(F=Gf,\ V_f=f^\mathsf TGf,\ d_f=-\kappa_4(M_f)/V_f^2\)。在 \(c,d\) 同乘窗权求和，再对 \(a,b\) 求和，给
\[
  \sum_{a,b} \frac{f_a f_b}{G_{ab}}\,
          E_{00}\!\left[(F(a)-(G_{H-C_b} f)(a))^2\right]
                 \le \tfrac12 d_f V_f^2 .                             \tag{5}
\]
可先在连通正耦合图计算。这是原磁窗的四点预算，无需另一枚辅助有源磁根。

## 四个宏观体窗中的同一枚真空簇

在[共同尺度](four-point.md)上，取四枚边长各为 \(R\) 的小固定倍数、两两相距 \(\ge\delta R\) 的格盒 \(W_i\)，全部装入 \(Q_{R/64}\)。记 \(\chi_R=\sum_{Q_R}G,\ h_R=\chi_R/R^3\)。存在 \(c>0\)，使以下事件在原双真空中概率至少为 \(c\)：有同一枚分量在四个 \(W_i\) 中**各有至少 \(c\chi_R\) 个站**。常数可依赖盒形和间距。

具体地，令 \(m_i(C)=|C\cap W_i|,\ Y=\sum_C\prod_i m_i(C)\)。不同盒之间 \(G\asymp_\delta h_R\)，由 (1) 有 \(EY\gtrsim\chi_R^4\)。二次矩中若由两个不同分量各接四站，整簇揭露后在余图用四站圈上界及 GKS，贡献至多 \(C\chi_R^8\)。同一簇接八个标记时用已有的八站 Hamilton 圈上界。每个体窗仅有两个标记，因此每窗最多出现一条窗内圈边。该边在两端均匀求和后的平均 \(O(\chi_R/R^3)\)，不同的窗内边用不同的求和变量。所有跨窗边至多 \(C h_R\)。所以 \(EY^2\lesssim\chi_R^8\)。舍去某一 \(m_i(C)<\eta\chi_R\) 的项时，用三站圈上界，其期望损失至多 \(C\eta\chi_R^4\)。对四窗求和、固定小 \(\eta\)，再用二矩法即得所述正概率。[三、四、八站圈估计与簇质量截断](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

现在取一个固定光滑磁窗 \(f_R\)，在上述各窗及第五枚宏观窗上有正下界。独立均匀抽 \(b\in W_1\)、\(a\) 在第五窗，两者相距固定正比例 \(R\)。令 \(H_b\) 表示 \(C_b\) 在四个 \(W_i\) 各含至少 \(c\chi_R\) 站。在同一列尺度上有
\[
 \Pr(H_b)\asymp h_R,\qquad
 d_{f_R}\ \ge\ c'\,
 E\!\left[\left.
  \left(\frac{F(a)-(G_{H-C_b}f_R)(a)}{F(a)}\right)^2
            \right| H_b\right].                                     \tag{6}
\]
第一项下侧用刚证明的四窗同簇事件，再在 \(W_1\) 均匀取标，至少 \(c\chi_R\) 枚站能选中该簇。上侧用 \(E|C_b\cap W_2|=\sum_{x\in W_2}G(b,x)^2\lesssim R^3h_R^2\) 及 \(H_b\) 的质量门槛。对第二项，把 (5) 限于选定的 \(a,b\) 两窗，\(G_{ab}\asymp h_R,\ F(a)\asymp\chi_R,\ V_f\asymp R^3\chi_R\)。无条件的平均相对平方损失至多为 \(C d_{f_R}h_R\)，再除以 \(\Pr(H_b)\) 即得 (6)。在原无限自由态可固定格窗后作自由耗尽；所用二矩由有限阶圈界一致控制，标记簇也可先在大盒内读取。

也可以保住**四个不同磁端窗**。设 \(f_3,f_4\) 为分别支撑于 \(W_3,W_4\) 且各有固定正平台的窗，\(F_i=Gf_i\)，记 \(L_i(a)=[F_i(a)-(G_{H-C_b}f_i)(a)]/F_i(a)\)。令 \(a,b\) 仍独立均匀取在第五窗、第一窗，定义
\[
 d_{\rm sep}=
 \frac{ E_{a,b}[-\kappa_4(\sigma_a,\sigma_b,M_{f_3},M_{f_4})]}
      { E_{a,b}[F_3(a)F_4(b)+F_4(a)F_3(b)]}.
\]
分母是两种原交叉 Wick 权的平均，在本列与 \(\chi_R^2\) 同阶。对 (4) 的 \(c,d\) 分别用 \(f_3,f_4\) 求和，\(G_{ab}\asymp h_R,\ F_i(a)\asymp\chi_R\)，且两种损失均非负。再限制于同一 \(H_b\)，得到 \(d_{\rm sep}\gtrsim E[L_3(a)L_4(a)\mid H_b]\)。两个损失在同一枚实际清除的簇上测量。因四个磁端都在固定分离的正体积窗，一致正下界可按原宽窗方差归一返回非高斯子列。

(6) 已将一枚实际跨越四个体窗的真空簇按原取样价格供给出来。若所有子列都高斯，清除此簇对另一个宏观源点的相对磁势损失须在该条件律中按平方均值趋零。仅计算删去的自旋站本身，在与 \(a\) 分离的窗中用所证的 \(c\chi_R\) 站和每站 \(G(a,x)\asymp h_R\)，只保证 \(O(h_R)\) 量级的相对损失。还没有证明穿过该簇的其余磁传输会损失固定份额。[在普通磁根上检验实际二矩](pair-moment.md)
