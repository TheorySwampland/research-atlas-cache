# 非纯深谷的临界层厚度与边界白噪声

在[真实薄层磁预测](magnetic-thin-set.md)的非纯深谷原宽列 \(R\to\infty\) 上，取已收敛的原磁场。以 \(F(R^{-2})\) 归一的极限传播子写作
\[
   {\cal F}(v)=a/v+b+K(v),\qquad a>0,\quad b>0,\qquad
             K(v)=\int_{(0,\infty)}(v+m)^{-1}\rho(dm).
\]
取 \(f\in C_c^\infty(\{1<z_3<2\})\) 为固定非零正体窗，\(X_s(f)=(s^3F(s^{-2}))^{-1/2}\sum_x f(x/s)\sigma_x\)。在**未来原宽** \(s=wR\) 预测这枚窗，允许使用厚度 \(|z_3|\le h\) 内每一原自旋的任意线性组合。令其最佳线性解释方差为 \(V(R,w,h)\)。取 \(c>0\)、正整数 \(w\)，以及 \(h=\lfloor cR/w\rfloor\)；以下 \(R\) 的极限沿同一原宽列。则
\[
 \lim_{w\to\infty}\limsup_{R\to\infty} V(R,w,\lfloor cR/w\rfloor)
 =\lim_{w\to\infty}\liminf_{R\to\infty} V(R,w,\lfloor cR/w\rfloor)
 = \int_{\mathbb R^2}
 \frac{|u_f(k)|^2}{(2|k|)^{-1}+b/(2ac)}\frac{d^2k}{(2\pi)^2},
 \qquad
 u_f(k)=\frac{\int e^{-|k|z}\widehat f(k,z)\,dz}{2|k|}.              \tag{1}
\]
即在这段真实观测的双极限中，最佳线性界面读数的费用恰是无质量 GFF 的面谱再加平坦的二维白噪谱 \(b/(2ac)\)。这里 \(h\) 是层的**半厚度**。\(c\downarrow0\) 时右端趋零，\(c\uparrow\infty\) 时趋向无质量 GFF 的全部反射协方差。任意有限个 \(c\) 及可数稠密组都可通过让 \(w=w_R\uparrow\infty\) 足够慢，沿原格真宽实现 (1)；所得 \(h=o(R)\) 的同一物理层在初始 \(R\) 上线性解释趋零，在未来 \(wR\) 上取得 (1) 的严格正份额。结论给出两步极限与相应对角列；没有指定 \(w_R\) 相对原格收敛误差的普适增加速率。

## 先把全部微观线性读数带回连续层

固定 \(w\)，未来尺度的归一谱、白噪及无质量系数为
\[
 C_w(\xi)=\frac{{\cal F}(|\xi|^2/w^2)}{{\cal F}(w^{-2})},\qquad
 b_w=\frac{b}{{\cal F}(w^{-2})},\qquad
 a_w=\frac{a w^2}{{\cal F}(w^{-2})}\to1.
\]
半厚度在该尺度为 \(\delta=c/w^2\)。前篇 (2)–(3) 的紧性也适用于任意固定闭层：任一几乎最优的原系数，方差归一至多一后，沿子列得到支撑在 \(D_\delta=\{|z_3|\le\delta\}\) 的 \(L^2\) 权 \(v_w\)。它满足
\[
        \|v_w\|_{C_w}^2=\int |\widehat v_w(\xi)|^2 C_w(\xi)
                       \frac{d^3\xi}{(2\pi)^3}\le1,
\]
且与 \(X_s(f)\) 的交叉极限为 \(\langle f,C_w v_w\rangle\)。范数下半连续性可先在紧频环带中使用：缩放原谱一致有界并依坐标单调性几乎处处趋向 \(C_w\)，而其平方根乘上有界光滑测试强 \(L^2\) 收敛；系数 Fourier 在紧带上弱 \(L^2\) 收敛。再让紧带耗尽。交叉极限的小频和高频由前篇 (3) 后的截断支付。支撑由分布收敛保留。因此用所有连续层中这些 \(v_w\) 的上确界给原预测方差上盖。对任意固定支撑于开层的光滑测试，则其协方差和方差都由原格二点收敛直接取得下盖。

## 将法向大频率与低频传播分别收费

对上述连续层中的任一单位费用权，令 \(H_w(x')=\int v_w(x',z)\,dz\)。因 \(C_w\ge b_w+a_w/|\xi|^2\)，白噪费用至少为 \(b_w\|H_w\|_2^2/(2\delta)\)。其中
\[
                    b_w/(2\delta)\longrightarrow b/(2ac).
\]
可沿子列令 \(H_w\rightharpoonup H\) 于 \(L^2(\mathbb R^2)\)。同时 \(v_w\to H\otimes\delta_0\) 于分布：\(\sqrt{2\delta}\|v_w\|_2\) 有界，故对每枚 Schwartz 测试，将深度 \(z\) 的切片改取深度零只产生 \(o(1)\)。Coulomb 范数的弱下半连续性及上述白噪费用分别给
\[
       \int |\widehat H(k)|^2
          \Big[\frac1{2|k|}+\frac b{2ac}\Big]\frac{d^2k}{(2\pi)^2}
                      \le1 .                                            \tag{2}
\]
在两项求下极限之前可沿同一子列使其各自取得极限。\(C_w-a_w/|\xi|^2\) 非负，且每个固定 \(f\) 在该余核下的方差趋零，因为 \(C_w\to |\xi|^{-2}\) 且 \(C_w\le\max(1,|\xi|^{-2})\)。所以它同 \(v_w\) 的交叉量也趋零。Coulomb 部分按其 Hilbert 范数弱收敛，分布极限唯一决定弱极限。因而预测协方差的极限为 \(\int\overline{u_f(k)}\widehat H(k)\,d^2k/(2\pi)^2\)。按 (2) 取上确界即得 (1) 的上盖。

为达此界，先给定 \(H\in C_c^\infty(\mathbb R^2)\)，取 \(\zeta\in C_c^\infty(-1,1)\)、\(\int\zeta=1\)，用原层内的固定光滑源
\(v_w(x',z)=H(x')\delta^{-1}\zeta(z/\delta)\)。其 Coulomb 方差趋向 \(\int |\widehat H|^2/(2|k|)\,d^2k/(2\pi)^2\)，白噪方差趋向 \((b/(ac))\|\zeta\|_2^2\|H\|_2^2\)。全部正质量的剩余方差趋零。核查这最后一点，只需 Stieltjes 表示本身：对 \(t\le1\) 有 \(K(t)\le 1/t\)，且 \(tK(t)\to0\) 于 \(t\downarrow0\)，因为零质量原子已计入 \(a/t\)。在 \(|\xi|\le w\)，归一余谱受 \(C/|\xi|^2\) 控制并逐点趋零。乘以 \(|\widehat H(k)|^2|\widehat\zeta(\delta q)|^2\) 后可由全空间可积的 \(C|\widehat H(k)|^2/(|k|^2+q^2)\) 支配，其法向积分仅给 \(C|\widehat H(k)|^2/|k|\)。在 \(|\xi|>w\)，换变量 \(q'=\delta q\)，系数 \([\delta{\cal F}(w^{-2})]^{-1}\) 有界。对每个 \(q'\ne0\)，\((|k|^2+(q'/\delta)^2)/w^2\to\infty\)，故 \(K\) 趋零；\(K(1)|\widehat H(k)|^2|\widehat\zeta(q')|^2\) 给可积上盖。交叉项随即趋向前段的 \(u_f\) 配对。

让 \(\zeta\) 近似 \([-1,1]\) 上的均匀单位质量，可使 \(\|\zeta\|_2^2\downarrow1/2\)。再在 (2) 的加权 Fourier 范数中取所有 \(H\) 的 Riesz 上确界。切掉很小和很大切向频率后可先作 Fourier 光滑近似，其逆变换是 Schwartz 函数，再在实空间切至紧支撑；后一步的 \(L^1,L^2\) 误差同时趋零，足够控制 \(|k|^{-1}\) 权。这给 (1) 的下盖。两端 \(c\) 的极限由正被积项和控制收敛给出；固定 \(c\) 的实格对角选择可同时确保 \(h\to\infty\)、\(w=o(R)\)。若还要在同一片 \(h=o(R)\) 上达到未来宽的**全部**线性反射份额，可再令 \(c\to\infty\) 足够慢并保持 \(c/w\to0\)。给定全层时的方差上盖始终由最近平面的原反射协方差取得。

## 两端的原窗读数

写 \(V(c)\) 为 (1) 右端，\(\nu=b/(2ac)\)，\(\widehat H(k)=2|k|u_f(k)\)。则
\[
 V(c)=\int\frac{|\widehat H(k)|^2}{2|k|(1+2\nu|k|)}
                    \frac{d^2 k}{(2\pi)^2}.
\]
当 \(c\downarrow0\)，因 \(\widehat H(k)=\int f+O(|k|)\) 于原点，单位圆盘上按半径积分主项得到 \((\int f)^2\log(1+2\nu)/(8\pi\nu)\)，误差及盘外部分均为 \(O_f(1/\nu)\)。而 \(V(\infty)-V(c)=\nu\int |\widehat H(k)|^2/(1+2\nu|k|)\,d^2k/(2\pi)^2\)。因此
\[
 V(c)\sim\frac{a(\int f)^2}{4\pi b}\,c\log(1/c)\quad(c\downarrow0),
 \qquad
 V(\infty)-V(c)\sim\frac{b\|H\|_2^2}{2ac}\quad(c\uparrow\infty).       \tag{3}
\]
这还限制了在薄界面上读出相同方差所需的非线性范围。[热浴单调耦合](magnetic-thin-set.md)式 (4)–(5) 的实际有限宽估计，把半径 \(m\) 内任意单调局部读数的非负加权和同 \(X_s(f)\) 的归一协方差上盖于 \(C\exp[C(m+1)^3]\sqrt{V(R,w,h)}\)。这里耦合遍历的盒有 \(O((m+1)^3)\) 个站，二点移到盒中心至多付 \((\tanh\beta_c)^{-3m}\)，常数与所选函数均无关。因此令 \(c\downarrow0\) 时，若这类局部叠加要保留真实全层预测的任一固定正份额，其格半径必须满足 \((m+1)^3\ge c_0\log(1/c)\) 对所有充分小 \(c\) 成立。量词是对每个 \(c,m=m(c)\) 先取 (1) 的原宽和未来倍率两个极限，再送 \(c\downarrow0\)，也允许相应的慢对角。这里全层条件均值的方差在该双极限趋于 \(V(\infty)>0\)，由最近原平面的反射公式决定。
