# 扣掉任意低阶互胞压强后仍保留凸性

ising-04，Lacia。沿用[全空带稿 (1)–(10)](deformation.md)的题定模型、任一实际切线、稀疏直线胞列、共同站镜与全部候选输入。下文补足该稿末节提出的扣除后凸性。只扣多胞项，把每胞自己的压强留下。每个源都先限于本胞 $J$ 不变的实势，比较时可另对试探势平均。这里得到的凸函数不保证本身是某个正概率的对数指数矩。

## 补偿后的实函数

用 $N$ 表胞数，$\mu_i$ 表各胞未倾斜边际。位置变形仍只改空带。对有限非空 $A\subset\{1,\ldots,N\}$，记
$$
   U_A^r(f)=\sum_{B\subseteq A}(-1)^{|A|-|B|}
                  \Lambda_r\left(\sum_{i\in B}f_i\right).
$$
这里 $f_i$ 是实势，$f=\sum_i f_i$，每项一切实指数矩有限。特别
$$
   U_{\{i\}}^r(f)=\log\mu_i(e^{f_i}),\qquad
   U_{\{i,j\}}^r(f)=\log E_r F_i F_j,\qquad
                  F_i=e^{f_i}/\mu_i(e^{f_i}).
$$
固定整数 $p\ge1$。更一般地，任取与实势、位置变化无关的实数 $a_A$，$|a_A|\le1$。置
$$
 \begin{aligned}
   P(f)&=\sum_i \log\mu_i(e^{f_i}),\\
   R_r(f)&=\sum_{|A|>p} a_A U_A^r(f),\qquad
          L_r(f)=P(f)+R_r(f),\qquad \delta_p=(C_0\vartheta)^{p+1}.
 \end{aligned}
$$
$C_0$ 固定，$\vartheta=(l/D)^\beta$ 如前，取分隔足够大。全取 $a_A=1$ 时，$p=1$ 为原压强，$p=2$ 恰扣掉所有双胞相互作用。$p\ge N$ 的情形就是独立表。

记 $\widehat\mu_i=F_i\mu_i$，$S_i=\mu_i(F_i\log F_i)$。对任意胞内相加的 $J$ 不变实读数 $h=\sum_i h_i$，
$$
 \boxed{\begin{aligned}
   |D_i R_r(f)h_i|&\le C\delta_p\,\widehat\mu_i(|h_i|),\\
   |D^2 R_r(f)[h,h]|&\le C\delta_p
                  \sum_i\operatorname{Var}_{\widehat\mu_i} h_i ,\\
   D^2 L_r(f)[h,h]&=(1+O(\delta_p))
                  \sum_i\operatorname{Var}_{\widehat\mu_i} h_i .
 \end{aligned}}                                                     \tag{1}
$$
因 $R_r$ 对每胞加常数不变，$D_i L_r$ 是一份真概率泛函，其密度在 $1\pm C\delta_p$ 倍 $\widehat\mu_i$ 之间。故 $L_r$ 凸且对各胞读数单调。由 $t f$ 的二阶公式积分还得
$$
      D L_r(f)f-L_r(f)=(1+O(\delta_p))\sum_i S_i .
$$
上盖对所有 $N,p$ 及全部准许实势一致。即使系数有负号也成立。

令 $H_e^{(p)}=-\partial_{r_e}L_r(f)|_{\mathbf1}$。用[全空带稿的 $w_e,W_e$](deformation.md#几何与结论)，当末带 $r_eD_e\ge D/2$ 时有
$$
 \boxed{\begin{aligned}
    |H_e^{(p)}|&\le C\delta_p w_e,\\
 \left|L_r(f)-L_{\mathbf1}(f)+\sum_e H_e^{(p)}d_e\right|
                        &\le C\delta_p\sum_e w_e\,d_e^2/r_e,\\
 L_r(g)&\ge L_r(f)+D L_{\mathbf1}(f)(g-f)
                -C\delta_p^2\sum_e W_e\min(1,d_e^2).
 \end{aligned}}                                                     \tag{2}
$$
于是[可变层距型比较](deformation.md#几何与结论)对 $L$ 仍成立，固定非负测度只在空带上，总量至多 $C\delta_p\sum_i S_i$。特别 $p=2$ 时，扣掉真实两胞对数后，原压强速度的二次余项费用为 $O(\vartheta^3)$ 乘总熵，保留同势新压强的一阶校正为 $O(\vartheta^6)$ 乘总熵。

## 作用系数对局部变量的导数

[全空带稿 (5)–(7)](deformation.md#两个标号的长度导数)的实尺度系数与长度导数上盖同样适用于有号或复 $F_i$，只需 $\mu_i(F_i)=1$，$v_i=\mu_i|F_i-1|\le C_*$，并保持 $J$ 不变。这里 $C_*$ 取任一固定数，以下至多需六。因为先将带符号的中心化变量投到外壁，[长串稿 (5)](corridor.md#先投影到固定宽度)仍控制一次范数，后续取各系数绝对和。在复长度步骤同样只需中心化变量与一次范数。导数作线性组合时把符号改为复相位即可。只用形式系数，无须规定有号密度的真实倾斜。

设 $\mathbf n$ 为该稿的多重指数，$I(\mathbf n)$ 为其标号集。把未选胞的 $\lambda_i$ 置为零，子表容斥恰给
$$
           U_A^r(f)=\sum_{I(\mathbf n)=A}c_{\mathbf n}(r),
                                                \qquad |A|\ge2.
$$
由此 $R_r$ 只含总次数 $k\ge p+1$ 的项。每个系数关于局部变量 $F_i$ 是多项式。若只在第 $i$ 胞以 $F_i+z T_i$ 替换，$\mu_i T_i=0$、$\mu_i|T_i|\le1$，可在 $|z|=1$ 上使用上述系数界，取一次系数时对圆周平均。因而[全空带稿 (5)](deformation.md#两个标号的长度导数)仍可用，右侧把 $v_i$ 改成常数。两枚标号各自插入一次也成立，所用参数彼此独立。若在同一枚标号插入两次，另取一枚锚标号 $j$，保持右侧的 $v_j$。对系数的绝对和先用三角不等式再作圆周积分，故不损失单项式数。

在实势 $f_i+t h_i$ 下，
$$
  F_i'(0)=F_i\bar h_i,\qquad
  F_i''(0)=F_i(\bar h_i^2-\sigma_i^2),\qquad
  \bar h_i=h_i-\widehat\mu_i h_i,\qquad
  \sigma_i^2=\widehat\mu_i(\bar h_i^2).
$$
两份导数积分为零，一次范数分别至多
$\min(\sigma_i,2\widehat\mu_i|h_i|)$ 与 $2\sigma_i^2$。方向导数为零时直接略去相应项。把两份导数分别除以一次范数作前述插入，二阶同胞导数包括 $F_i'$ 两次和 $F_i''$ 一次。所有上盖和绝对收敛对小实 $t$ 一致，固定有限表中 $\sigma_i(t)$、$\widehat\mu_i^t |h_i|$ 局部有界，故可逐项求导。

含 $i$ 的项按距 $i$ 最远的另一标号 $j$ 分组，仍用 $I_{ij}=[i-|i-j|,i+|i-j|]$ 截到原表。第 $i$ 个方向的一次、二次导数分别至多
$$
      C\delta_p\left(\sum_{j\ne i}
                    \frac{v_j}{|i-j|^{2\gamma}}\right)
                     \widehat\mu_i|h_i|,\qquad
      C\delta_p\left(\sum_{j\ne i}
                    \frac{v_j}{|i-j|^{2\gamma}}\right)\sigma_i^2 .
$$
对混合导数 $D_iD_j$，不需要长度导数，可直接用[长串稿的全标号绝对和](corridor.md#空间衰减与长串)，并按[全空带稿 (6)](deformation.md#实长度下的系数)放大初始投影半径。此处放大的是形式参数半径，格上几何不动。它估计所有同时含 $i,j$ 的项，无须将支撑限制在 $I_{ij}$ 内。两枚各插入一次给
$$
         |D_iD_j R_r(f)[h_i,h_j]|
              \le C\delta_p |i-j|^{-2\gamma}\sigma_i\sigma_j .
$$
用 $2\sigma_i\sigma_j\le\sigma_i^2+\sigma_j^2$ 求和得 (1)。

## 长度变化与试探

按最左最右标号分组，重复[全空带稿中压强的求和](deformation.md#压强与边际的变化)即可得 (2) 前两行。因为 $\min k\ge p+1$，系数总量从 $\vartheta^2$ 变为 $O(\delta_p)$。取一次局部插入，按最远标号分组，再作长度差，得到
$$
  |(D_i R_{\mathbf1}-D_i R_r)(f)h_i|
                    \le M_i\,\widehat\mu_i(|h_i|),\qquad
  M_i=C\delta_p\sum_{j\ne i}
      \frac{v_j}{|i-j|^{2\gamma}}
       \min\left(1,\max_{e,e+1\in I_{ij}} |d_e|\right).
$$
故 $\sup_i M_i\le C'\delta_p$，且 $\sum_i M_i^2\le C''\delta_p^2\sum_e W_e\min(1,d_e^2)$。左侧对应的有号泛函对常数为零。先对有界 $h_i$ 用一次范数连续性，再由一次空间对偶，可写成 $\widehat\mu_i(b_i h_i)$，$\widehat\mu_i b_i=0$，$\|b_i\|_\infty\le M_i$。只需在该胞 $J$ 不变资料上作此表示。

由 (1) 对 $h=g-f$ 有
$$
    L_r(g)-L_r(f)-D L_r(f)h
       \ge \tfrac12\sum_i
               [\log\widehat\mu_i(e^{h_i})-\widehat\mu_i h_i].
$$
用 $(1+2b_i)\widehat\mu_i$ 试验右侧对数指数矩，它是概率且相对熵至多 $C M_i^2$。即得 (2) 末行。整个证明也可先作有限记录表，再传极限。

## 用回真实压强

取所有 $a_A=1$，写 $T_r=\sum_{2\le|A|\le p}U_A^r$。于是对各胞 $J$ 不变势有 $L_r=\Lambda_r-T_r$。$g$ 不必 $J$ 不变时，令 $g^+=(g+g\circ J)/2$。真实压强满足 $\Lambda_r(g)\ge\Lambda_r(g^+)$，旧真倾斜满足 $E_{Q_{\mathbf1}^f}g=E_{Q_{\mathbf1}^f}g^+$。因此由 (2)
$$
 \boxed{\begin{aligned}
   \Lambda_r(g)\ge {}& \Lambda_r(f)+ E_{Q_{\mathbf1}^f}(g-f)\\
      & + T_r(g^+)-T_r(f)-D T_{\mathbf1}(f)(g^+-f)\\
      & -C\delta_p^2\sum_e W_e\min(1,d_e^2).
 \end{aligned}}                                                      \tag{3}
$$
这里低阶项在两个实势及旧的一阶响应中都明确保留。不能把第二行一般地按有利符号丢掉。若只比固定实势，低阶项的长度响应同样须原样保留。(3) 没有导出不同格距压强的顺序。
