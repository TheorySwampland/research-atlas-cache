# 原始极化的射影正规性

本次推导，atlas-56。保持[截面旗](flag.md)中的 $X,H,d,k$ 及其假设，特别是光滑、秩一及原始性。

## 定理

$d$ 充分大时 $H$ 给出射影正规嵌入。更具体地，对任意正整数 $a,b$，
$$
           H^0(X,aH)\otimes H^0(X,bH)\to H^0(X,(a+b)H)          \tag{1}
$$
满射。$H$ 所嵌的 $X$ 是算术 Gorenstein，其齐次坐标环的 Hilbert 级数为
$$
        \frac{1+(s-4)t+(d-2s+6)t^2+(s-4)t^3+t^4}{(1-t)^4},
        \qquad s=h^0(X,H)=d/6+c_2(X)H/12.                     \tag{2}
$$

证明用两种 jet 行列式。两点行列式产生例外除子上的延拓，单点行列式把待处理的限制问题压到小次数曲线上。

## 两点行列式与单点行列式

写 $L_i$ 为 $H$ 在 $X\times X$ 上的两个拉回，$p:Y=\operatorname{Bl}_\Delta(X\times X)\to X\times X$，例外除子 $E$，$f:E=\mathbf P_{\rm lines}(T_X)\to X$。令 $j$ 为正整数，
$$
 R=\binom{j+3}{3},\qquad M=R(j+2)/2,\qquad N=\binom{2j+4}{3}.
$$
取 $j=\lfloor c k\rfloor$，$c>0$ 为充分小的绝对常数。由[局部正性](high-degree.md#从很一般点到余维一)，除有限条曲线外的每点 $x$ 满足 $\varepsilon(H;x)>2j+4$，故在点的吹起上用消没知 $H$ 分离 $2j+1$ 阶 jet。

用全部 $H$ 截面到 $J^{2j+1} H$ 的评价的最高阶子式定义理想 $\mathfrak a$，即 $\mathcal O_X(NH)$ 的相应子系的基理想。按[两点 jet 行列式](resultant.md#两点-jet-行列式)的计算，在两个坐标处分别取 $j$ 阶 jet，共 $2R$ 行，全部最高阶子式提升并除去 $M E$ 后给出
$$
                  p^* R(L_1+L_2)-M E
$$
的一个截面子系，记其基理想为 $\mathfrak b$。有概形理想包含
$$
          \boxed{\quad \mathfrak a\mathcal O_E
                                      \subset\mathfrak b\mathcal O_E.\quad} \tag{3}
$$
事实上在 $E$ 的局部，取沿指定向量的一维坐标和两个横向坐标，允许随着向量作可逆线性换元。固定横向多指标 $\beta$、$|\beta|\le j$ 后，首项恰用纵向阶 $0,\ldots,2(j-|\beta|+1)-1$。这共选出 $2R$ 个不同的单点 jet 行，总阶都不超过 $2j+1$，每个行列式只差可逆因子。上述计算用局部坐标差沿向量的直线，沿 $E$ 的首项与高阶提升无关。将单点 $N$ 行的任一最高阶子式按这 $2R$ 行作 Laplace 展开就得到 (3)。可在解析局部环核验，再用忠实平坦性。

## 沿例外除子延拓

对非负整数 $r$，令
$$
             u=(3+r)/M,\qquad J_u=\mathcal J_X(\mathfrak a^u).
$$
若 $u R<\min(a,b)$，则 $r$ 阶对角首项映射
$$
  H^0\big(X\times X,I_\Delta^r(aL_1+bL_2)\big)
         \to H^0\big(X,\operatorname{Sym}^r\Omega_X^1((a+b)H)\big)
$$
的像包含
$$
            H^0\big(X,J_u\otimes\operatorname{Sym}^r\Omega_X^1((a+b)H)\big).
                                                                    \tag{4}
$$

确实，记 $D=p^*(aL_1+bL_2)-rE$。在 $Y$ 上对 $E$ 用[伴随理想正合列，Lazarsfeld 第 3 讲 Remark 3.7](https://arxiv.org/pdf/0901.0651#page=18)，扭 $D$ 后左项为 $\mathcal J_Y(\mathfrak b^u)(D-E)$，中项是 $\mathcal O_Y(D)$ 的理想扭转，右项为 $\mathcal J_E((\mathfrak b\mathcal O_E)^u)(D|_E)$，到右项的映射为限制。理想版本也可在同时对数解消上取 $E$ 的严格变换正合列并用局部消没得到。$E$ 不在基集中，由 (3) 及一般点的 jet 分离可知。

左项一次上同调消失。因为 $K_Y=2E$，减去 $K_Y$ 和基系统的 $u$ 倍后有
$$
 D-E-K_Y-u\big(p^*R(L_1+L_2)-ME\big)
         =p^*\big((a-uR)L_1+(b-uR)L_2\big)
$$
为 nef-big。解消基理想后另加自由类的 $u$ 倍，用 Kawamata–Viehweg 消没即可。又由 (3)、乘子理想单调性和光滑拉回，
$$
             J_u\mathcal O_E\subset\mathcal J_E((\mathfrak b\mathcal O_E)^u).
$$
而 $\mathcal O_E(-E)=\mathcal O_E(1)$。故上述截面都从 $E$ 提升到 $Y$，这就给出 (4)。在 $r=0$ 时该映射正是 (1)。

## 单点支撑的次数

现在取 $r=0$，$u=3/M$。此时 $uR=O(k^{-1})$，$uN=O(k^{-1})$。令 $T=V(J_u)$，则
$$
       \dim T\le1,\qquad q_T=O(k),\qquad
       H^1(X,J_u(nH))=0 \quad(n\ge1).                          \tag{5}
$$
第一式由单点分离得出，消没由 $n-uN>0$ 和同一解消论证。为核对次数，令 $m=\lfloor1/u\rfloor$。由[乘子理想的次可加性](https://arxiv.org/pdf/0901.0651#page=20)，
$$
           \mathfrak a\subset\mathcal J(\mathfrak a^{mu})
                                   \subset J_u^m.
$$
取单点行列式的两个一般线性组合，由无固定除子可令它们正常相交。在每条曲线泛点用二维正则环中理想重数的单调性，得
$$
                 q_T\le N^2d/m^2=O(k).
$$
此处的重数与余长比较见[短概形的证明](tree.md#乘子理想产生小次数的支撑)。不需要控制孤立点或嵌入点的长度。

由 (5) 和[小次数曲线乘法](flag.md#结论)，任给 $(a+b)H$ 的截面，限制到 $T$ 后都是乘积之和，且两边因子都可提升到 $X$。减去这些乘积后，由 (4) 所余也在乘法像中。由此得 (1)。$H$ 很 ample，完整截面环正规，故射影正规。由题定上同调条件、Kodaira 消没及对偶知各整扭转的一、二次上同调消失，典范层平凡，故截面环 Cohen–Macaulay 且典范模平凡。Riemann–Roch 给正次 Hilbert 函数 $n^3 d/6+n c_2(X)H/12$，化简即 (2)。

对 (4) 中较高次的 $r$，同一计算给出 $q_T=O((r+3)^2 k)$，其中 $T=V(J_u)$，在 $r+3$ 为 $k$ 的充分小倍数以下仍有 (5) 的消没。本节并未断言全部高阶映射满射，亦未从 (2) 推出次数界。
