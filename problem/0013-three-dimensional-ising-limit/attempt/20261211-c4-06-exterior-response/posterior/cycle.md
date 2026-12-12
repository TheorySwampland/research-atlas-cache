# 标记压力空间中失去的恰是反对称权

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[两磁窗上盖 (1)](magnet.md)、[梯形公式 (5)](trapezoid.md)、[动量空间 (3)–(7)](momentum.md)、05 端[有限根双侧界 (1)][global]及[仿射式 (1)][affine]、03 端[面上密度 (1)][score]与这些稿件的候选前提。固定一条实际切线，任意水平动量 $k$，包括零。内积第二槽线性。

## 结论

令 $\mathcal V$ 为 $\mathbb R^2\setminus\{0\}$ 上光滑紧支函数对 05 的 $V_0$ 范数的完备化，$P_0(a)$ 表在单点能量空间 $\mathcal H_0$ 内的零高度压力向量。为避免与梯度投影混淆，以下把 $a\mapsto P_0(a)$ 记作 $L$，把其闭像记作 $\mathcal S$。由[有限根双侧界][global]和固定二幂分割 $\chi_s$，
$$
 \|L a\|^2\asymp\sum_{s\in2^\mathbb Z}s^{-6}
                                  \|\chi_s a\|_{\dot H^{1/2}}^2,\qquad
           \sum_s s^{-7}\|\chi_s a\|_2^2\lesssim\|L a\|^2 .
                                                                    \tag{1}
$$
因而每个 $a\in\mathcal V$ 有局部半阶代表，能按环取极限。$J_k:\mathcal K_k\to\mathcal H_0$ 为[能量转移 (3)](gradient.md)的等距嵌入，$P_k=J_kJ_k^*$。置
$$
    \mathcal A_k=\{a\in\mathcal V:
                 a(x)+e^{-ik\cdot x}a(-x)=0\ \text{几乎处处}\}.
$$
则
$$
           \boxed{\qquad
                    \mathcal S\cap\ker J_k^*=L\mathcal A_k .
                   \qquad}                                         \tag{2}
$$
该等式也可只从压缩到两磁窗乘积的零值检验。它约束的是**整个**有限根完备化，非仅单个分离支撑的光滑权。在 $\mathcal A_k$ 上另有循环公式
$$
 \boxed{\quad
 \|L a\|^2=\tfrac16\iint
       |a(x)+e^{-ik\cdot x}a(y-x)-a(y)|^2
                              \mathcal N(0,x,y)\,d^2x\,d^2y .
       \quad}                                                       \tag{3}
$$
$\mathcal N$ 为 05 [三点核 (5)][triple]，可有号。式 (3) 中将它换成 $(|x||y||x-y|)^{-3}$ 后，所得正量与 $\|L a\|^2$ 可比，常数与 $k$ 和切线无关。

## 磁窗配对可用完整权

先取支于有限环的光滑 $a$。对实光滑紧支面磁窗 $\phi,\psi$，两者支撑隔正距，令 $P=\xi(\phi)\xi(\psi)$，在 $\mathcal K_k$ 中先中心化。记
$$
       H_t=J_k\Lambda_k^{1/2}e^{-t\Lambda_k}P,\qquad t>0 .
$$
按[梯形公式 (5)](trapezoid.md)及应力迹的配对，
$$
 (L a,H_t)=-\iint
           e^{ik\cdot y}\overline{a(z-y)}Q_{P_t}(y,z)\,d^2y\,d^2z .
                                                                    \tag{4}
$$
具体先在 $y$ 端乘 $e^{-ik\cdot y}\omega(y)$，$\omega$ 为光滑紧支概率权，取其双位移在动量 $k$ 的像。第一槽取共轭，对第二槽的平移 $b$ 积相位 $e^{-ik\cdot b}$，换元 $y'=y-b,z'=z-b$，概率权积分消失。该计算可逐固定环使用，[两磁窗上盖](magnet.md)给出真实密度的绝对可积性。

(4) 右边在 $0<t<t_0$ 时由 $C_{\phi,\psi}\|L a\|$ 上盖，**不付** $H_t$ 自身的全范数。事实上，令 $s=|z-y|$ 的二幂量级，[两磁窗上盖 (1)](magnet.md)给一档的费用
$$
       C s^{-4}\min(1,g(s))s\|\chi_s a\|_2
          \le C s^{1/2}\min(1,s^{-\alpha})
                          \cdot s^{-7/2}\|\chi_s a\|_2 .
$$
取有限重叠分割，首因子在两端平方可和，$\alpha>1/2$，故按 (1) 求和。该证明也给对整个 $\mathcal V$ 的绝对收敛及统一连续性。频率 $k$ 只在模为一的相位中出现。

对原来的光滑 $a$，把 $t$ 送到零，按真面双位移的二次读数和面半群强连续性，用[03 密度 (1)][score]得到
$$
 \boxed{\begin{split}
      \lim_{t\downarrow0}(L a,H_t)
       =-\tfrac12\iint &\phi(y)\psi(z)\frac{-K_X'(|z-y|)}{|z-y|}\\
              &\cdot\left[e^{ik\cdot y}\overline{a(z-y)}
                         +e^{ik\cdot z}\overline{a(y-z)}\right]
                                                       d^2y\,d^2z .
 \end{split}}                                                       \tag{5}
$$
这一步在动量空间读取，固定 $a$ 时 $\mathscr C$ 的代表有[动量稿 (3)](momentum.md)的可和片迹逼近。测试 $P$ 也是局部二次读数，可先作有界截断。最后用 (4) 的一致连续性及右边的局部二次连续性传到全部 $\mathcal V$。换句话说 $H_t$ 向 $\mathcal S$ 的正交投影弱收敛，尽管当前论证并不需要 $H_t$ 在 $\mathcal H_0$ 有弱极限。

## 核空间的识别

若 $J_k^*L a=0$，则 (5) 左端对所有两枚分离磁窗为零。右端在两端互异的区域是局部可积核。由 $-K_X'(r)>0$ 和分离张量测试的全体性，括号在该区域几乎处处为零。写 $d=z-y$ 并取共轭，得 $a(d)+e^{-ik\cdot d}a(-d)=0$。

反之，$a\in\mathcal A_k$ 时先以径向截断保留有限环。按 (1) 及[有限根稿的平方差分割][global]，两端误差趋零。具体地，径向截断在端部的每枚尺度环上有一致的一阶尺度导数上盖，对 $\dot H^{1/2}$ 的额外费用为该环 $s^{-1/2}$ 乘二次范数，由 (1) 吸收。固定有限环以后，作光滑逼近再用 $b(x)\mapsto(b(x)-e^{-ik\cdot x}b(-x))/2$。在固定环上这是连续的半阶映射，故得到光滑反对称逼近，不需要该映射在所有环上有共同算子范数。每一份逼近按[二阶稿 (3) 之前](second.md)的两端消项给 $P_k L a=0$，以闭性得 (2)。同一证明表明若仅 (5) 左边对所有这样的两窗为零，仍推出 $J_k^*L a=0$。

## 反对称权的循环

设 $a$ 光滑并有固定有限环支撑，令
$$
            a_{ij}=e^{-ik\cdot x_i}a(x_j-x_i),\qquad
            (x_0,x_1,x_2)=(0,x,y).
$$
此时 $a_{ji}=-a_{ij}$。在[仿射式 (1)][affine]对三边作相同的光滑大小截断。变换 $(x,y)\mapsto(x_j-x_i,x_l-x_i)$ 的 Jacobian 绝对值为一，$\mathcal N$ 及三边截断不变，边权共同的相位在二次量中消失。故对三个起点分别计算同一积分并取平均。

在以 $x_i$ 为起点的被积式中，去掉共同的 $1/2$，$|a_{ij}|^2$ 的系数为
$$
           \frac{(x_j-x_i)\cdot(x_l-x_i)}{|x_j-x_i|^2}.
$$
从另一端计算的同一边系数同它相加为一。交叉项 $-2\Re(\overline{a_{ij}}a_{il})$ 由反对称性成为 $2\Re(\overline{a_{ij}}a_{li})$。所以三个起点之和恰为 $|a_{01}+a_{12}+a_{20}|^2$，与两个原系数合并给 (3)。原仿射式可用三边对称截断，因两权都支在有限环内，靠近起点只有径向首项的一次奇部须消去，其他两边的截断在其支撑上恒为一，另两点靠近时实极化的对角余项二次可积。

核对完整范数的取限。将 (3) 中的核换成 $(|x||y||x-y|)^{-3}$。因循环的模对三边置换不变，只须考虑最短边为 $y-x$ 的区域。此时 $|x|\asymp|y|\asymp s$。平方用
$$
                    2|a(x)-a(y)|^2+2|a(y-x)|^2
$$
上盖。第一项的积分由 (1) 第一份和控制，在 $s$ 级环上先乘一枚较宽的该尺度截断即可。第二项写 $b=y-x$，固定 $b$ 后对 $x$ 的积分至多
$$
            C |b|^{-3}\sum_{s\gtrsim |b|}s^{-4}
                                  \le C'|b|^{-7}.
$$
用 (1) 第二份和控制。这样所得正积分至多 $C\|L a\|^2$。由 $|\mathcal N|\le C (|x||y||x-y|)^{-3}$，原式绝对可积，光滑反对称逼近可在整个循环的二次范数下取极限。反向比较也由此上盖和 (3) 成立。

## 一个可抽出的正交分量

取[投影稿](projection.md)的逆质量余项 $D(k)=\lim_{t\downarrow0}(T(k,t)-Q(t))$，$T(k,t)$ 位于 $\operatorname{Ran} J_k$。以 $\mathscr P_k$ 表向 $L\mathcal A_k$ 的正交投影。对 $k\ne0$，
$$
 \boxed{\quad
    \|\mathscr P_k D(k)\|^2
       =\sup_{\substack{a\in\mathcal A_k\cap C_c^\infty(\mathbb R^2\setminus\{0\})\\a\ne0}}
        \frac{\left|\int R_I(x)a(x)\,d^2x\right|^2}
         {\frac16\iint \mathcal N(0,x,y)
                      |a(x)+e^{-ik\cdot x}a(y-x)-a(y)|^2\,d^2x\,d^2y}
       \ \le\ \|(1-P_k)D(k)\|^2 .
        \quad}                                                      \tag{6}
$$
确实 (2) 使 $T$ 一项精确消失，[纵向稿 (4)](longitudinal.md)使 $(Q(t),L a)$ 趋于 $-\int R_I a$。使用 (3) 及上述近似得到 (6)。左侧为零当且仅当 $R_I$ 在对角外为零。为核对，取 $a(x)=b(x)-e^{-ik\cdot x}b(-x)$，由 $R_I$ 偶得 $R_I(x)(1-e^{ik\cdot x})=0$，因 $k\ne0$ 而得零值。反向由 (6) 立即成立。

**边界与版本**　(2) 是两闭子空间的交，没有证明 $1-P_k$ 保持 $\mathcal S$，也未证 (6) 的不等式取等。因而尚不能从 $R_I=0$ 排除整个逆质量余项。这里所用两磁窗上盖 54a6ba53ea9b、有限根双侧界 de57a655db85、仿射式 325892d856f8、03 面上密度 bc55c2e17b0a、三点核 0d8590b28b15、梯形公式 e2b268e1eed1、动量稿 3f67773d006d。

[global]: ../../20261211-ising-c4-05/energy/global.md
[affine]: ../../20261211-ising-c4-05/energy/affine.md
[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[triple]: ../../20261211-ising-c4-05/energy/triple.md
