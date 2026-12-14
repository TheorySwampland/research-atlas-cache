# 整层剪切在最坏真面图样上的消去

沿用[逐层稿 (1)–(7)](instant.md)、[空间平方 (4)](squarefield.md)、[逐站求和 (7)–(8)](solverange.md)、[定标的一阶模板第 3、5 节](curved.md)、[原格差分在分离配对上的用法](area-loss.md)第 5 节及其上游纸面候选。另用[实背景赔率第 2 节](fielddisk.md)，仅用零外场下任意共同钉扎的比较，不需要有质量时的估计。所有计算在题定格。下页将把符号传到[两张有孔的真面](lwhole.md)。

## 1　从典型图样到任意图样

取底面图样 $\eta\in\{-1,1\}^{\mathbb Z^2}$，用上半空间耗尽的共同版本。$m_\eta,\Gamma_\eta$ 分别记上侧条件均值与条件协方差。记 $o_i=(i,1)$，$H=\sigma_{(0,R)}/g_R$，$g_R^2=E[\sigma_0\sigma_{(0,R)}]$。设
$$
 \begin{split}
  P_j(x)&=\sigma_x(\sigma_{x+e_j}+\sigma_{x-e_j})/2,\qquad
  D=P_3-(P_1+P_2)/2,\\
  C_{R,i}&=R^{3/2}\Gamma_\eta(\sigma_{o_i},H),\\
  Y_R(i,n)&=R^{5/2}\sum_z\Gamma_\eta(\sigma_{o_i},D(z,n)),\qquad
  F_R(i/R,n/R)=Y_R(i,n)/C_{R,i}.
 \end{split}
$$
逐图样 $C_{R,i}>0$。沿任意实现磁切线 $X$ 的格列，任意 $0<a<b<\infty,\ B<\infty$，
$$
 \boxed{\quad
    X\text{ 固定}\quad\Longleftrightarrow\quad
    \sup_{\eta}\max_{\substack{|i|_\infty\le BR\\aR\le n\le bR}}
                           |F_R(i/R,n/R)|\longrightarrow0 .
 \quad}                                                           \tag{1}
$$
甚至可只取 $i=0$ 和任一条 $n/R\to t>0$。此处上确界允许在选取格距、根、高度后敌意挑选整个底面，含任意零概率无限图样。原先[逐层稿 (5)](instant.md)给在一张通常样本上的局部一致性。加强的原因在于反射范数对**局部的迹力**能控制最坏图样，随后才在平面上求和。若一开始就对整层用固定缓冲密度比，会付无穷面积的费用。

## 2　一枚局部模板的最坏预测

写 $\delta_j=(\tau_{e_j}-\tau_{-e_j})/2$，按[一阶模板](curved.md)的记号取
$$
  B_{jj}=-(P_j-\bar P)/l_D,\quad B_{ij}=-\bar F_{ij}/l_F\ (i\ne j),
  \qquad U=-3\sum_{j=1}^3\delta_j B_{j3}.
$$
$\bar F$ 为[模板稿](area-loss.md)的四个方格对角键差均值，$\bar P=\sum P_j/3$。$U$ 关于第三坐标镜反射奇。输入给出两条不同的估计。
其一，$U$ 给定半宽 $m/4$ 的立方外的条件均值至多 $Cm^{-4}$，在上确界范数中成立。其二，在实现固定 $X$ 的列上，$m/R$ 在任一正紧区间内，
$$
     m^8 E\big|m_\eta(U(0,m))\big|^2
       =-m^8 E[U(0)U(2me_3)]\longrightarrow0 .                    \tag{2}
$$
等号用真面分隔与反射。极限用 $U$ 的分离插入为 $\partial_3\Theta$，固定场的迹二点消失。变尺度一致性由抽取 $m/R$ 的收敛子列即得。没有把点模板本身的二次矩当成 $O(m^{-8})$。

仍沿固定列。对 $n\asymp R$，现证
$$
                  \sup_{\eta,z} n^4|m_\eta(U(z,n))|\to0 .         \tag{3}
$$
平移只需 $z=0$。在高度 $r=\lfloor n/2\rfloor$ 插入第二张整面，置 $m=n-r$。用 $\xi$ 记第二面的图样，$V(\xi)=m^4m_\xi(U(0,m))$，此处以第二面为原点。先把 $m^4U$ 换成附近半宽 $\lfloor m/4\rfloor$ 清洁壳上的有界预测。若 $\xi,\xi'$ 在半宽 $Lm$ 的方片内相同，则
$$
             |V(\xi)-V(\xi')|\le C L^{-\lambda}
$$
对某 $\lambda>0$，直接用[实背景赔率](fielddisk.md)控制该壳联合律受远资料的变化，或用[涨落稿 (6)](axisdet.md)的证明。令 $V_L$ 为真空下 $V$ 关于该方片的条件均值。因每份有限图样有正概率，$|V-V_L|\le CL^{-\lambda}$ 逐图样成立。固定 $L$ 时，即使给定任意第一面，该方片对真空的密度比至多 $K_L<\infty$，用两者之间固定比例的空隙。于是塔式给
$$
       m^4 |m_\eta(U(0,n))|
          \le C L^{-\lambda}+K_L\|V_L\|_1
          \le C L^{-\lambda}+K_L\|V\|_2 .
$$
先用 (2)，再令 $L\to\infty$。这一步特意使用真空条件均值作有限片近似，避免在尾误差前乘 $K_L$。

## 3　再放回一枚靠壁的根

固定 $a,b,B$。在根附近取半宽 $cR$ 的半盒，$c$ 足够小，整个半盒在高度 $n/2$ 以下。将根自旋投到侧顶壁，其振幅由[半壁比较](solverange.md)第 2 节及[逐层稿](instant.md)第 2 节至多
$C R^{-3/2}C_{R,i}$。再条件于高度 $\lfloor n/2\rfloor$ 以下的全部记录，$U(z,n)$ 的预测由 (3) 至多 $o(R^{-4})$。故
$$
     \sup_{\eta,i,n,z}
       \frac{R^{11/2}}{C_{R,i}}
          |\Gamma_\eta(\sigma_{o_i},U(z,n))|\longrightarrow0 .     \tag{4}
$$
指标 $i,n$ 总在上述窗中。要对 $z$ 求和还须一个紧性界。按[逐层稿 (6)](instant.md)及[逐站求和 (8)](solverange.md)的同一两端半盒证明，$L\ge L_0$ 时
$$
 \frac{R^{7/2}}{C_{R,i}}\sum_{|z-i|_\infty>LR}
          |\Gamma_\eta(\sigma_{o_i},U(z,n))|\le C L^{-2\kappa}.
$$
具体地在距离 $d\asymp 2^j LR$ 取两枚互离半盒。第一端振幅至多 $C d^{-3/2}W_{i,cd}$，第二端为 $C R^{-4}(R/d)^{1+\kappa}$，$W_{i,cd}/C_{R,i}\le C(d/R)^{1/2-\kappa}$。乘 $O(d^2)$ 即能逐档求和。$B_{j3}$ 同样有绝对可和性，只将 $R^{-4}$ 换成 $R^{-3}$。因此水平差分可完整消掉，
$$
 \sum_z\Gamma_\eta(\sigma_{o_i},U(z,n))
   =\frac1{l_D}\sum_z\Gamma_\eta\big(\sigma_{o_i},
                           D(z,n+1)-D(z,n-1)\big).
$$
结合 (4) 在定长窗中的和及尾界，
$$
 \sup_{\eta,i,n} R\,|F_R(i/R,(n+1)/R)-F_R(i/R,(n-1)/R)|\to0 .
$$
每次跨两层，沿各自奇偶类走到高度 $n'\in[HR,HR+2]$，先固定大 $H$。同一估计可用于扩大后的固定窗。由[空间平方 (4)](squarefield.md)及单层上盖，
$$
 |F_R(i/R,n'/R)|\le C H^{-5/2} W_{i,n'}/C_{R,i}
                                 \le C H^{-2-\kappa}.
$$
最后送 $H\to\infty$ 得 (1) 正向。反向只用[逐层稿 (4)](instant.md)。整个证明不要求从一次典型样本的收敛推出最坏样本的收敛。

## 4　相反分支中的正负环和所有阶的代价

下面取 $n/R\to t>0$，记 $C=C_{R,0},\ Y=Y_R(0,n)$。假设同一实现列上 $X$ 非固定。则有 $\delta>0,\ L<\infty,\ c>0$，及两件只读
$$
               2\delta R\le |j|_\infty\le LR
$$
的底面事件 $A_\pm$，允许依赖 $R,n$。对所有充分大的 $R$，
$$
 \boxed{\quad
     \pi(A_\pm)\ge c,\qquad A_-=-A_+,\qquad
       \pm F_R(i/R,n/R)\ge c
       \quad (|i|_\infty\le\delta R,\ \eta\in A_\pm).
 \quad}                                                           \tag{5}
$$
这包括把环内余下的全部自旋、环外直到无穷的自旋任意改写。事实上由[逐层稿 (4)](instant.md)，有某个 $u>0$ 使 $\pi(|F_R(0,n/R)|>4u)$ 具有正下盖，否则取趋零子列抵触该式。翻号奇对称分出两个方向。用该稿 (7) 的逐图样近似，误差小于 $u$，近似可反对称化。取近似超过 $3u$ 的两件事，再按该稿第 2 节的空间 Hölder 缩小 $\delta$ 即得。由[差分上盖](area-loss.md)第 5 节，对单层竖直一步用上一节两端半盒的求和，$\delta_3$ 换前差亦可，得到 $|F_R(i/R,(n+1)/R)-F_R(i/R,n/R)|\le C/R$。故 (5) 可让两件事同时覆盖 $t$ 附近一整个固定小高度窗。

对每个非负递增 Borel 函数 $\phi$，有统一的
$$
  E_\pi[\mathbf1_{A_\pm}\phi(\pm Y)]
               \ \ge\ c_1 E_\pi[\phi(c_2 C)] .                    \tag{6}
$$
左端仅在事件内计算。证明取 $l=\lfloor\delta R/4\rfloor$，则 $C\asymp_\delta W_{0,l}$ 逐图样成立。$W_{0,l}$ 只读内片，与 $A_\pm$ 有固定倍率空隙，用[逐站求和第 2 节](solverange.md)所引的双侧分离赔率和 (5) 即得。特别在非固定列上
$$
            \inf_{1\le q\le\infty}
               \frac{\|Y\|_{L^q(\pi)}}{\|C\|_{L^q(\pi)}}\ge c_3 .
$$
固定列上相同比值取**上确界**也趋于零，直接用 (1)。可让 $q$ 以任意速度趋向无穷。更强的是 (6) 能将正实轴上的所有指数矩与无符号磁振幅比较，比较中只能损失自变量的固定倍率和总乘数。

## 5　[单站零点](kzero.md)的尺度可严格小于磁二点给出的尺度

只在本节加用[正振幅 (3)](rootpositive.md)、[一阶响应 (4)](firstsign.md)及其候选输入。令 $m_R=\sqrt R\,g_R$。沿上述非固定列，有一个统一 $\epsilon>0$ 使对于充分大的 $R$，
$$
 \boxed{\begin{aligned}
     &\pi\{\pm Y\ge R^\epsilon/m_R\}\ge c_X/R ,\\
     & Z_R(z)=E_\pi e^{zY^2}
          \text{ 有非实根 }\zeta,\qquad
            0<\Re\zeta\le|\zeta|<m_R^2 R^{-\epsilon}.
 \end{aligned}}                                                   \tag{7}
$$
因 $m_R^2\le C R^{1-2\alpha}$，这比仅用一次臂的 $2\gamma<2\alpha-1$ 多一份严格幂。未假设磁指数存在。

先取 $S=2^{\lfloor\log_2 R\rfloor}$，记 $C_S=C_{S,0}$，$L(q)=\log E_\pi C_S^q$。则 $L(1)=\log m_S+O(1)$，$L(2)=O(1)$，$c\log S\le L''(q)\le C_0\log S$ 于 $1\le q\le2$。因此
$$
      L'(2)\ge L(2)-L(1)+c'\log S .
$$
在归一的 $C_S^2$ 重权下，$\log C_S$ 的均值和方差分别是 $L'(2),L''(2)$。故 $C_S\ge S^{c'/2}/m_S$ 的概率趋于一。换回真面只付 $C_1 S$，因为 $C_S^2\le C_1 S$。$C\asymp C_S$ 逐图样成立，$m_R\asymp m_S$。用 (6) 并缩小 $\epsilon$ 得首式。

记 $M_j=E_\pi Y^{2j}$。由[单站零点 (1)](kzero.md)，$M_1\asymp_X1$，$E_\pi|Y|\le C m_R$，故 $M_2\to\infty$。由该稿第 3 节分拆比较，每个固定 $j\ge2$ 的累积量为 $(1+o(1))M_j$。首式给
$$
                M_j\ge c_X R^{-1}(R^{2\epsilon}/m_R^2)^j.
$$
若圆盘 $|z|<r=m_R^2 R^{-\epsilon}$ 无零，取 $\log Z_R(0)=0$ 的分支。因为 $Y^2\le C_2 R$，实部上盖 $C_2 Rr$。在半径 $r/2$ 上积分实部 Fourier 系数给累积量至多 $C_j R r^{1-j}$。两界之比至少为常数乘 $R^{j\epsilon-2}/r$，取固定 $j>2/\epsilon$ 矛盾。左半平面小根和实根如原稿排除。正轴任意 $u>0$ 同时有 $\log Z_R(u)\ge uR^{2\epsilon}/m_R^2-\log R-O_X(1)$。未把 $Z_R$ 当成线性外场的配分函数。
